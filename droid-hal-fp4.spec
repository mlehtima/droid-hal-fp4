%define device FP4
%define vendor fairphone

%define rpm_device fp4

%define vendor_pretty Fairphone
%define device_pretty Fairphone 4

%define droid_target_aarch64 1

#define installable_zip 1

%define have_custom_img_boot 1
%define have_custom_img_recovery 1

%define enable_dtbo_update 1

# want adreno quirks is required for browser at least, and other subtle issues
%define android_config \
#define WANT_ADRENO_QUIRKS 1\
%{nil}

%define makefstab_skip_entries /odm /product /system /system_ext /vendor

Requires: droid-system

%define straggler_files \
/bugreports\
/cache\
/d\
/sdcard\
%{nil}

%include rpm/dhd/droid-hal-device.inc
