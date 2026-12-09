@echo off
chcp 65001 >nul
echo ============================================================================
echo   Starting Hardware-Accelerated macOS Sequoia 15.4.1 VM (WSL2 KVM + WSLg)
echo   Host CPU: Intel Core i7-10700 (KVM + Hyper-V Enlightened VMCS)
echo   Display : Native Windows GUI Window via WSLg (GTK) + VNC on 127.0.0.1:5900
echo   Safety  : Default network isolated (-netdev user,restrict=on) for malware!
echo             Pass --online if you are running "Reinstall macOS Sequoia".
echo ============================================================================

set NET_OPT=restrict=on
if "%1"=="--online" (
    echo [INFO] Online mode enabled for Apple OS installation / recovery download.
    set NET_OPT=restrict=off
)

wsl -d macos-kvm-box -- sh -c "modprobe kvm_intel && echo 1 > /sys/module/kvm/parameters/ignore_msrs && cd /root/macos/OSX-KVM && [ -f OVMF_VARS_PERSIST.fd ] || cp OVMF_VARS-1920x1080.fd OVMF_VARS_PERSIST.fd && exec qemu-system-x86_64 -enable-kvm -m 6144 -cpu Skylake-Client-v4,kvm=on,vendor=GenuineIntel,vmx=off,vmware-cpuid-freq=on,-pdpe1gb -smp 4,sockets=1,dies=1,cores=4,threads=1 -machine q35 -rtc base=utc -global ICH9-LPC.disable_s3=1 -global ICH9-LPC.disable_s4=1 -global ICH9-LPC.acpi-pci-hotplug-with-bridge-support=off -device nec-usb-xhci,id=xhci -global nec-usb-xhci.msi=off -device usb-kbd,bus=xhci.0 -device usb-tablet,bus=xhci.0 -device isa-applesmc,osk='ourhardworkbythesewordsguardedpleasedontsteal(c)AppleComputerInc' -drive if=pflash,format=raw,readonly=on,file=OVMF_CODE_4M.fd -drive if=pflash,format=raw,file=OVMF_VARS_PERSIST.fd -smbios type=2 -device ich9-ahci,id=sata -drive id=OpenCoreBoot,if=none,snapshot=on,format=qcow2,file=OpenCore/OpenCore.qcow2 -device ide-hd,bus=sata.2,drive=OpenCoreBoot -drive id=InstallMedia,if=none,file=BaseSystem.img,format=raw -device ide-hd,bus=sata.3,drive=InstallMedia -drive id=MacHDD,if=none,file=mac_hdd_ng.img,format=qcow2 -device ide-hd,bus=sata.4,drive=MacHDD -netdev user,id=net0,%NET_OPT%,hostfwd=tcp::2222-:22 -device virtio-net-pci,netdev=net0,id=net0,mac=52:54:00:c9:18:27 -device vmware-svga -display gtk -vnc 127.0.0.1:0"
pause
