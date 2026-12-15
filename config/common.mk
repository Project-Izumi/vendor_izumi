# Copyright 2026 Project Izumi
# SPDX-License-Identifier: Apache-2.0
# Inherit before vendor/kasumi's common configuration.
TARGET_CUSTOM_BOOT_ANIMATION := vendor/izumi/media/bootanimation.zip

# Izumi owns its version and OS resources; Kasumi remains the attributed base.
PRODUCT_VERSION_MAJOR := 0
PRODUCT_VERSION_MINOR := 1
PRODUCT_VERSION_MAINTENANCE := 0
PRODUCT_VERSION_CODENAME := Konata
PRODUCT_ENFORCE_RRO_EXCLUDED_OVERLAYS += vendor/izumi/overlay
PRODUCT_PACKAGE_OVERLAYS += vendor/izumi/overlay

# Replace the inherited gallery instead of packaging unused Kasumi artwork.
PRODUCT_PACKAGES += IzumiWallpapers

# Regular product apps. Android handles install consent for each source.
PRODUCT_PACKAGES += FDroid IzumiAuroraStore
