#!/bin/sh
set -e

INITRD=$1
OUT=$2

CMDLINE='console=tty0 systemd.show_status=false loglevel=1 vt.global_cursor_default=0'

mkimg() {
    cat /boot/Image.gz /boot/sm8250-xiaomi-pipa-$1.dtb > Image.gz-dtb

    python3 mkbootimg.py --kernel Image.gz-dtb --ramdisk "$INITRD" --base 0x00000000 --kernel_offset 0x00008000 \
        --ramdisk_offset 0x01000000 --second_offset 0x00000000 --tags_offset 0x00000100 --pagesize 4096 \
        --header_version 0 --cmdline "$CMDLINE" --output "$2"
}

# One image per panel variant, the default one is CSOT
mkimg csot "$OUT"
mkimg csot "${OUT%.img}-csot.img"
mkimg tianma "${OUT%.img}-tianma.img"
