---
title: "[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "东南亚/全球"
date: "2024-05"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透

## 1. 事件摘要与核心载体
OceanLotus（APT32）针对东南亚及周边多行业目标，惯用双扩展名伪装文档（`.doc.exe`）、假冒 macOS 办公压缩包及供应链投毒手法，结合多阶段隐蔽加载器（如 SPECTRALVIPER）窃取商业与政务情报。

## 2. 端侧交互行为链（4 阶段）
1. 经鱼叉邮件或被劫持站点投递双扩展名可执行文件或伪造 macOS 文档包 → 2. 利用系统默认隐藏后缀或办公软件图标诱骗用户双击运行 → 3. 展示正常诱饵文档掩人耳目，后台静默植入多阶段后门 → 4. 长期驻留终端并加密回传涉密资料。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字邮件正文（以政务公文、行业报告与合作文件为主）。

## 4. 3B Agent 端侧防御与检测要点
强制显示文件真实扩展名并校验可执行程序数字签名；3B Agent 重点拦截“伪装文档图标的二进制可执行文件”启动链。

## 5. 权威一手信源
- [ESET: OceanLotus External Espionage & Domestic Targeting](https://www.eset.com/blog/en/research/oceanlotus-external-espionage-domestic-targeting/)
- [ESET White Paper: OceanLotus (PDF)](https://web-assets.esetstatic.com/wls/2018/03/ESET_OceanLotus.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] APT_OceanLotus_FlashUpdate_05e5ba08]] — 真实 Objective-See `OceanLotus.zip` 实测 APT32 macOS 样本集（`FlashUpdate.app` + Universal Fat `2nd-stage.bin` `05e5ba08be06`），在 `Info.plist` 中直接伪冒苹果系统包名 `com.apple.Application` 并置 `LSUIElement=True` 隐藏界面，清除隔离属性后长期驻留窃密。
- [[[sample] APT_HiddenLotus_UnicodePDF_49cef22b]] — 真实 Objective-See `HiddenLotus.zip` 实测样本（`49cef22b042a`），APT32 针对越南目标将恶意 `.app` 目录命名为 `Lê Thu Hà (HAEDC).pℾf`（以 Unicode 字符 `ℾ` U+213E 伪造 `.pdf` 视觉扩展名），且携有效苹果开发者证书 `Daniele Wong (J6DX2J9UCA)` 与伪造 `com.apple.files` 标识，堪称 macOS 跨字符集文件扩展名欺诈教科书样本。
