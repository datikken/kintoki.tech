#!/usr/bin/env bash
#
# migrate_awg_vds.sh — перенос существующей установки AmneziaWG на новый VDS.
#
# Что делает (idempotent, можно перезапускать):
#   1. Ставит amneziawg (модуль ядра + инструменты) из PPA Amnezia.
#   2. Включает IP-форвардинг.
#   3. Кладёт серверный конфиг в /etc/amnezia/amneziawg/awg0.conf
#      (с автозаменой имени сетевого интерфейса в PostUp/PostDown).
#   4. Меняет Endpoint на новый IP во всех клиентских .conf.
#   5. Копирует каталог awg (ключи, клиенты, manage-скрипты) в /root/awg.
#   6. Открывает UDP-порт и запускает awg-quick@awg0.
#
# Использование:
#   sudo bash migrate_awg_vds.sh <НОВЫЙ_ПУБЛИЧНЫЙ_IP> [БАЗОВЫЙ_КАТАЛОГ]
#
#   [БАЗОВЫЙ_КАТАЛОГ] — каталог, куда перенесли файлы (по умолчанию — каталог,
#   где лежит этот скрипт). Внутри него будут найдены awg0.conf и каталог awg/.
#
# Пример:
#   sudo bash migrate_awg_vds.sh 203.0.113.7 /root

set -euo pipefail

# ---------------------------------------------------------------------------
# Настройки (берутся из перенесённых файлов автоматически, здесь только порт)
# ---------------------------------------------------------------------------
AWG_PORT=39743

# ---------------------------------------------------------------------------
# Цвета/вывод
# ---------------------------------------------------------------------------
info()  { printf '\033[1;34m[INFO]\033[0m %s\n' "$*"; }
ok()    { printf '\033[1;32m[ OK ]\033[0m %s\n' "$*"; }
warn()  { printf '\033[1;33m[WARN]\033[0m %s\n' "$*"; }
err()   { printf '\033[1;31m[FAIL]\033[0m %s\n' "$*" >&2; }
die()   { err "$*"; exit 1; }

need_root() {
    [[ $EUID -eq 0 ]] || die "Запустите от root: sudo bash $0 <IP> [каталог]"
}

valid_ip() {
    [[ "$1" =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}$ ]] || return 1
    local o; IFS=. read -r -a o <<< "$1"
    for n in "${o[@]}"; do
        (( n >= 0 && n <= 255 )) || return 1
    done
    return 0
}

# ---------------------------------------------------------------------------
# Аргументы
# ---------------------------------------------------------------------------
need_root

NEW_IP="${1:-}"
BASE_DIR="${2:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"

[[ -n "$NEW_IP" ]] || die "Укажите новый публичный IP VDS первым аргументом."
valid_ip "$NEW_IP" || die "'$NEW_IP' не похож на IPv4-адрес."
[[ -d "$BASE_DIR" ]] || die "Каталог '$BASE_DIR' не найден."

# ---------------------------------------------------------------------------
# Поиск перенесённых файлов
# ---------------------------------------------------------------------------
SERVER_SRC=$(find "$BASE_DIR" -type f -name 'awg0.conf' | head -n 1)
CLIENT_CONFS=$(find "$BASE_DIR" -type f -name '*.conf' | sort -u || true)

[[ -n "$SERVER_SRC" ]] || die "Не найден awg0.conf внутри '$BASE_DIR'."
[[ -n "$CLIENT_CONFS" ]] || die "Не найдены клиентские .conf внутри '$BASE_DIR'."

AWG_DIR_SRC="$(dirname "$(find "$BASE_DIR" -type f -name 'manage_amneziawg.sh' | head -n 1)" 2>/dev/null || true)"
# fallback: каталог awg ищем по ключам
if [[ -z "$AWG_DIR_SRC" ]]; then
    AWG_DIR_SRC="$(dirname "$(find "$BASE_DIR" -type f -name 'server_private.key' | head -n 1)" 2>/dev/null || true)"
fi

info "Перенесённые файлы:"
info "  серверный конфиг : $SERVER_SRC"
info "  каталог awg      : ${AWG_DIR_SRC:-<не найден, будет пропущен>}"
info "  клиентских .conf : $(printf '%s\n' "$CLIENT_CONFS" | grep -c .)"
info "  новый IP         : $NEW_IP"
info "  порт             : $AWG_PORT/udp"

# ---------------------------------------------------------------------------
# ШАГ 1. Проверка ОС (PPA Amnezia собирает пакеты под Ubuntu/Debian)
# ---------------------------------------------------------------------------
info "Шаг 1: проверка ОС…"
if [[ -r /etc/os-release ]]; then
    . /etc/os-release
    OS="${ID:-unknown}"
else
    OS="unknown"
fi
case "$OS" in
    ubuntu|debian)
        info "ОС: ${PRETTY_NAME:-$OS} — поддерживается."
        ;;
    *)
        die "ОС '$OS' не поддерживается этим скриптом (нужен Ubuntu/Debian). Используйте официальный установщик bivlked/amneziawg-installer."
        ;;
esac

# ---------------------------------------------------------------------------
# ШАГ 2. Установка amneziawg из PPA
# ---------------------------------------------------------------------------
info "Шаг 2: установка AmneziaWG…"
export DEBIAN_FRONTEND=noninteractive

apt-get update -y

# add-apt-repository требует software-properties-common
if ! command -v add-apt-repository >/dev/null 2>&1; then
    apt-get install -y software-properties-common
fi

# PPA Amnezia: ppa:amnezia/ppa
if ! grep -qrs 'ppa.launchpadcontent.net/amnezia' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null; then
    add-apt-repository -y ppa:amnezia/ppa
    apt-get update -y
fi

apt-get install -y \
    amneziawg-dkms \
    amneziawg-tools \
    wireguard-tools \
    dkms \
    build-essential \
    linux-headers-"$(uname -r)" \
    linux-headers-generic 2>/dev/null || apt-get install -y amneziawg-dkms amneziawg-tools wireguard-tools dkms build-essential linux-headers-"$(uname -r)"

# ---------------------------------------------------------------------------
# ШАГ 3. Загрузка модуля ядра
# ---------------------------------------------------------------------------
info "Шаг 3: загрузка модуля amneziawg…"
if modprobe amneziawg 2>/dev/null; then
    ok "Модуль amneziawg загружен: $(awk '{print $1}' /sys/module/amneziawg/version 2>/dev/null || echo 'ok')"
else
    warn "Не удалось загрузить модуль amneziawg сейчас (возможно, нужна перезагрузка после DKMS-сборки)."
    warn "Перезагрузите VDS и запустите скрипт снова: sudo bash $0 $NEW_IP $BASE_DIR"
fi

# ---------------------------------------------------------------------------
# ШАГ 4. sysctl: IP-форвардинг (нужен для ретрансляции peer→peer и NAT)
# ---------------------------------------------------------------------------
info "Шаг 4: включение IP-форвардинга…"
cat > /etc/sysctl.d/99-amneziawg.conf <<'EOF'
net.ipv4.ip_forward = 1
net.ipv6.conf.all.forwarding = 1
EOF
sysctl -p /etc/sysctl.d/99-amneziawg.conf >/dev/null
ok "net.ipv4.ip_forward = 1"

# ---------------------------------------------------------------------------
# ШАГ 5. Серверный конфиг → /etc/amnezia/amneziawg/awg0.conf
# ---------------------------------------------------------------------------
info "Шаг 5: установка серверного конфига…"
NIC=$(ip route show default 2>/dev/null | awk '{for(i=1;i<=NF;i++) if($i=="dev"){print $(i+1); exit}}')
NIC="${NIC:-eth0}"
info "Внешний интерфейс: $NIC"

mkdir -p /etc/amnezia/amneziawg
TMP_CONF=$(mktemp)
cp "$SERVER_SRC" "$TMP_CONF"

# Автозамена имени NIC в PostUp/PostDown (был eth0 — мог стать ens3/ens5/enp*)
if [[ "$NIC" != "eth0" ]]; then
    sed -i "s/-o eth0 /-o $NIC /g" "$TMP_CONF"
    ok "PostUp/PostDown: eth0 → $NIC"
fi

install -m 600 "$TMP_CONF" /etc/amnezia/amneziawg/awg0.conf
rm -f "$TMP_CONF"
ok "Конфиг установлен: /etc/amnezia/amneziawg/awg0.conf"

# ---------------------------------------------------------------------------
# ШАГ 6. Обновление Endpoint в клиентских .conf
# ---------------------------------------------------------------------------
info "Шаг 6: обновление Endpoint на $NEW_IP…"
while IFS= read -r c; do
    if grep -qE '^[[:space:]]*Endpoint[[:space:]]*=' "$c"; then
        sed -i -E "s/^(Endpoint[[:space:]]*=[[:space:]]*)[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+(:[0-9]+)/\1${NEW_IP}\2/" "$c"
        ok "$c → $(grep -E '^[[:space:]]*Endpoint' "$c" | head -n1 | sed 's/^[[:space:]]*//')"
    fi
done <<< "$CLIENT_CONFS"

# ---------------------------------------------------------------------------
# ШАГ 7. Копирование каталога awg → /root/awg (ключи, клиенты, manage)
# ---------------------------------------------------------------------------
if [[ -n "$AWG_DIR_SRC" && -d "$AWG_DIR_SRC" ]]; then
    info "Шаг 7: копирование каталога awg в /root/awg…"
    mkdir -p /root/awg
    cp -a "$AWG_DIR_SRC"/. /root/awg/
    chmod 700 /root/awg
    ok "Скопировано в /root/awg"
else
    warn "Шаг 7 пропущен: каталог awg не найден."
fi

# ---------------------------------------------------------------------------
# ШАГ 8. Файрвол: открыть UDP-порт
# ---------------------------------------------------------------------------
info "Шаг 8: открытие порта $AWG_PORT/udp…"
if command -v ufw >/dev/null 2>&1 && ufw status 2>/dev/null | grep -q 'Status: active'; then
    ufw allow "$AWG_PORT"/udp >/dev/null
    ok "UFW: разрешён $AWG_PORT/udp"
elif command -v ufw >/dev/null 2>&1; then
    # UFW установлен, но выключен — правило добавим на случай включения
    ufw allow "$AWG_PORT"/udp >/dev/null 2>&1 || true
    warn "UFW выключен — правило $AWG_PORT/udp добавлено, но не активно."
    warn "Включить при желании: sudo ufw enable (не забудьте разрешить SSH!)"
else
    # fallback: iptables
    iptables -C INPUT -p udp --dport "$AWG_PORT" -j ACCEPT 2>/dev/null || \
        iptables -I INPUT -p udp --dport "$AWG_PORT" -j ACCEPT
    ok "iptables: разрешён $AWG_PORT/udp (не персистентно — см. netfilter-persistent)"
fi

# ---------------------------------------------------------------------------
# ШАГ 9. Запуск сервиса
# ---------------------------------------------------------------------------
info "Шаг 9: запуск awg-quick@awg0…"
systemctl enable awg-quick@awg0 >/dev/null 2>&1 || true
if systemctl restart awg-quick@awg0; then
    ok "Сервис awg-quick@awg0 запущен."
else
    warn "Сервис не запустился. Частая причина: модуль ещё не перезагружен или"
    warn "amneziawg-tools старее протокола 3.1 в конфиге. Смотрите:"
    warn "  systemctl status awg-quick@awg0"
    warn "  journalctl -u awg-quick@awg0 -n 50"
fi

# ---------------------------------------------------------------------------
# ШАГ 10. Проверка
# ---------------------------------------------------------------------------
info "Шаг 10: проверка…"
echo
if ip link show awg0 >/dev/null 2>&1; then
    ok "Интерфейс awg0 поднят: $(ip -4 -o addr show awg0 2>/dev/null | awk '{print $4}')"
else
    warn "Интерфейс awg0 не поднят."
fi

if command -v awg >/dev/null 2>&1; then
    awg show 2>/dev/null || true
fi

echo
echo "===================================================================="
echo "Готово. Проверьте связь с клиента:"
echo "  sudo awg show            # пиры и последний handshake"
echo "  systemctl status awg-quick@awg0"
echo
echo "ВАЖНО про QR-коды и vpn:// файлы:"
echo "  .conf уже указывают на $NEW_IP — их можно импортировать напрямую."
echo "  .png / .vpnuri (QR) содержат старый IP. Перегенерируйте их на сервере:"
echo "  sudo bash /root/awg/manage_amneziawg.sh regen <имя_клиента>"
echo "===================================================================="
