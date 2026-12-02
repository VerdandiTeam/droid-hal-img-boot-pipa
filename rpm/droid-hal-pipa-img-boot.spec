%define device pipa

%define native_build 1
%define disable_tools 1

%define mkbootimg_cmd sh pipa-mkbootimg.sh %{initrd}

%define root_part_label userdata
%define lvm_root_size 8000

%define display_brightness_path /sys/class/backlight/ktz8866-backlight/brightness
%define display_brightness 1000

%global __spec_install_post \
install -D -m 644 hybris-boot-csot.img $RPM_BUILD_ROOT/boot/hybris-boot-csot.img\
install -D -m 644 hybris-boot-tianma.img $RPM_BUILD_ROOT/boot/hybris-boot-tianma.img\
install -D -m 644 hybris-recovery-csot.img $RPM_BUILD_ROOT/boot/hybris-recovery-csot.img\
install -D -m 644 hybris-recovery-tianma.img $RPM_BUILD_ROOT/boot/hybris-recovery-tianma.img\
%%{?__debug_package:%%{__debug_install_post}}\
%%{__arch_install_post}\
%%{__os_install_post}\
%{nil}

BuildRequires:  python3-base

%include initrd/droid-hal-device-img-boot.inc

%package -n droid-hal-%{device}-img-boot-panels
Summary:    Boot images for both %{device} panel variants
Requires:   droid-hal-%{device}-img-boot = %{version}-%{release}

%description -n droid-hal-%{device}-img-boot-panels
%{summary}

%files -n droid-hal-%{device}-img-boot-panels
%defattr(644,root,root,-)
/boot/hybris-boot-csot.img
/boot/hybris-boot-tianma.img
/boot/hybris-recovery-csot.img
/boot/hybris-recovery-tianma.img
