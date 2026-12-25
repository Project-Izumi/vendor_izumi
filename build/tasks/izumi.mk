# Copyright 2026 Project Izumi
# SPDX-License-Identifier: Apache-2.0
ifneq ($(filter izumi_%,$(TARGET_PRODUCT)),)
ifeq ($(TARGET_PRODUCT)-$(LINEAGE_BUILDTYPE),izumi_ocean-OFFICIAL)
.PHONY: izumi
izumi: target-files-package sign_target_files_apks ota_from_target_files avbtool
	@echo "Ocean target files are ready for sign_target_files_apks and ota_from_target_files. See the manifest OCEAN.md."
else
IZUMI_TARGET_PACKAGE := $(PRODUCT_OUT)/Izumi-$(LINEAGE_VERSION).zip
.PHONY: izumi
izumi: $(INTERNAL_OTA_PACKAGE_TARGET)
	$(hide) cp -f $(INTERNAL_OTA_PACKAGE_TARGET) $(IZUMI_TARGET_PACKAGE)
	$(hide) cd $(PRODUCT_OUT) && sha256sum $(notdir $(IZUMI_TARGET_PACKAGE)) > $(notdir $(IZUMI_TARGET_PACKAGE)).sha256sum
	@echo "Project Izumi package: $(IZUMI_TARGET_PACKAGE)"
endif
endif
