---
title: "[事件] AI深度伪造虚拟摄像头注入绕过银行与交易所视频活体KYC"
schema_version: "2.2"
hop: "Hop-35A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/英国/东南亚"
date: "2025-12"
tactics: ["Defense Evasion", "Initial Access"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] AI深度伪造虚拟摄像头注入绕过银行与交易所视频活体KYC

## 1. 事件摘要与核心载体
iProov（联合 MITRE ATLAS）、Sumsub 与 Entrust 2025–2026 报告披露，深度伪造虚拟摄像头注入攻击正迅速成为绕过银行与加密交易所远程 KYC 活体核验的主力手段（东南亚 2025 Q3 激增 720%，英国同比近翻倍）。攻击者在设备层以虚拟摄像头替代物理镜头直接注入合成视频流，令仅靠眨眼/转头检测的传统防线失效。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者搜集目标身份信息与高清人脸照片构建实时换脸合成模型 → 2. 在终端部署 OBS 等虚拟摄像头工具替换物理相机输入通道 → 3. 进入银行或交易所远程开户/大额风控活体核验流程直接注入合成流 → 4. 绕过缺乏通道完整性校验的活体检测，完成冒名开户或账户接管。

## 3. 权威披露原话与诱骗信号
> A deepfake played on a phone screen in front of the camera is a presentation attack; the same deepfake streamed through a virtual camera is an injection attack. Neither PAD nor deepfake detection stops the second on its own, so the solution should also verify that the camera feed hasn't been tampered with.

## 4. 3B Agent 端侧防御与检测要点
金融与政务核验端侧必须结合摄像头硬件流完整性校验（防注入）与主动防伪检测；3B Agent 重点识别金融核验期间活跃的虚拟摄像头驱动与推流框架。

## 5. 权威一手信源
- [iProov: MITRE ATLAS Publishes Critical KYC Vulnerability](https://www.iproov.com/press/mitre-atlas-publishes-critical-vulnerability-in-the-kyc-identity-process)
- [Sumsub: How Fraudsters Bypass Facial Recognition](https://sumsub.com/blog/facial-recognition-bypass/)
- [Entrust: 2026 Identity Fraud Report (PDF)](https://www.entrust.com/sites/default/files/2026-11/2026-identity-fraud-report.pdf)
