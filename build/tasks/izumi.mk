# Copyright 2026 Project Izumi
# SPDX-License-Identifier: Apache-2.0
ifneq ($(filter izumi_%,$(TARGET_PRODUCT)),)
IZUMI_TARGET_PACKAGE := $(PRODUCT_OUT)/Izumi-$(LINEAGE_VERSION).zip
.PHONY: izumi
izumi: $(INTERNAL_OTA_PACKAGE_TARGET)
	$(hide) cp -f $(INTERNAL_OTA_PACKAGE_TARGET) $(IZUMI_TARGET_PACKAGE)
	$(hide) cd $(PRODUCT_OUT) && sha256sum $(notdir $(IZUMI_TARGET_PACKAGE)) > $(notdir $(IZUMI_TARGET_PACKAGE)).sha256sum
	@echo "Project Izumi package: $(IZUMI_TARGET_PACKAGE)"
endif
