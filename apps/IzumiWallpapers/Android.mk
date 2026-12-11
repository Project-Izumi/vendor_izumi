# Copyright 2026 Project Izumi
# SPDX-License-Identifier: Apache-2.0
LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
LOCAL_PACKAGE_NAME := IzumiWallpapers
LOCAL_OVERRIDES_PACKAGES := Backgrounds
LOCAL_PRODUCT_MODULE := true
LOCAL_RESOURCE_DIR := $(LOCAL_PATH)/res
LOCAL_USE_AAPT2 := true
LOCAL_SDK_VERSION := current
include $(BUILD_PACKAGE)
