# Copyright 2026 Project Izumi
# SPDX-License-Identifier: Apache-2.0
# Inherit before vendor/kasumi's common configuration.
TARGET_CUSTOM_BOOT_ANIMATION := vendor/izumi/media/bootanimation.zip

# Izumi owns its version and OS resources; Kasumi remains the attributed base.
include vendor/izumi/config/version.mk
PRODUCT_SYSTEM_DEFAULT_PROPERTIES += ro.izumi.version=$(PRODUCT_VERSION_MAJOR).$(PRODUCT_VERSION_MINOR)$(if $(filter-out 0,$(PRODUCT_VERSION_MAINTENANCE)),.$(PRODUCT_VERSION_MAINTENANCE))
PRODUCT_ENFORCE_RRO_EXCLUDED_OVERLAYS += vendor/izumi/overlay
PRODUCT_PACKAGE_OVERLAYS += vendor/izumi/overlay

# Replace the inherited gallery instead of packaging unused Kasumi artwork.
PRODUCT_PACKAGES += IzumiWallpapers

# Regular product apps. Android handles install consent for each source.
PRODUCT_PACKAGES += FDroid IzumiAuroraStore
PRODUCT_PACKAGES += additional_repos.json additional_repos.xml
