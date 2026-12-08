---
title: "华为主题管理器导出组件 HW_SIGNATURE_OR_SYSTEM 权限边界绕过与任意代码执行"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A2"]
date: "2023-07-26"
source_vendor: "Doyensec"
source_url: "https://blog.doyensec.com/2023/07/26/huawei-theme-arbitrary-code-exec.html"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A2", "Hop239"]
---

# 华为主题管理器导出组件 HW_SIGNATURE_OR_SYSTEM 权限边界绕过与任意代码执行

> **平台**：Android ｜ **高危权限诱导子类**：`A2` ｜ **披露日期**：2023-07-26 ｜ **一手来源**：[Huawei Theme Manager Arbitrary Code Execution - Doyensec's Blog](https://blog.doyensec.com/2023/07/26/huawei-theme-arbitrary-code-exec.html)（Doyensec）

## 1. §0 诱骗环节与行为序列

Doyensec 研究团队披露了预装主题管理器应用的组件权限边界问题：受影响的高权预装组件暴露了可被未受信任输入或第三方应用触发的 Intent 路径，能够代发需要 huawei.android.permission.HW_SIGNATURE_OR_SYSTEM 签名/系统级权限的内部 Intent，导致恶意应用借道系统级组件功能跨越普通沙箱边界，威胁设备用户数据、敏感凭证与系统完整性。

- **典型诱饵与交互链**：诱骗安装普通第三方应用或加载恶意主题包 -> 构造特制 Intent 触发预装高权组件转发 -> 跨越 HW_SIGNATURE_OR_SYSTEM 权限边界。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 对 OEM 预装高权应用开展全量导出组件与 Intent 转发静态污点审计，严禁未校验调用方签名即代理高危系统 Intent。 |
| **HSDR（运行时行为检测与阻断）** | 在系统 IPC 层监测普通第三方进程通过预装特权应用间接发起高危系统权限操作的异常调用链。 |
| **page-tagger（界面/语义识别）** | 对非官方来源主题安装与异常跨应用跳转界面施加来源风险标识，防止静默触发高权组件。 |
| **3B Agent（端侧智能体研判与提示）** | 结合进程权限上下文与异常 Intent 代理路径，识别借道预装组件提权的边界绕过行为并阻断执行。 |

## 3. 一手参考来源

- [Huawei Theme Manager Arbitrary Code Execution - Doyensec's Blog](https://blog.doyensec.com/2023/07/26/huawei-theme-arbitrary-code-exec.html) — Doyensec（2023-07-26）
