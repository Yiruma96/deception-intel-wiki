---
title: "[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马"
category: APT攻击
tags: [APT攻击, FinSpy, GravityRAT, macOS监控, 内核扩展, 假加密聊天应用]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马

## 1. 威胁背景与活动脉络
商业监控套件 **FinSpy（FinFisher）** 与区域 APT 远控 **GravityRAT** 分别代表两类典型 macOS 定向监控路径：前者冒充系统认证服务 `logind` 并尝试借提权安装内核扩展 `logind.kext` 实现深度拦截；后者以开源/自研安全聊天客户端（如 `Enigma`）为社会工程诱饵，借 PyInstaller 封装跨平台窃取浏览器凭据、通讯记录与本地文件。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_ModularSpyware_SMSDeleteFramework_Suite_03ce636f|[sample] APT_ModularSpyware_SMSDeleteFramework_Suite_03ce636f（模块化苹果生态监控套件SMSDelete.framework实样：配套WifiList与PushMessage独立签名Framework实施短信灭迹与无线情报窃取）]]（`sha256:03ce636fa5e4` · 本地实样已落盘）
- [[[sample] APT_FinSpy_LogindKext_1cf36a2d]] — 真实 Objective-See `FinSpy.zip` 实测 macOS 商业间谍套件（`1cf36a2d8a22`，8.45 MB），以 `org.logind.ctp.archive` 打包伪装系统登录服务 `logind`，附带内核扩展 `logind.kext` 与 `logind.plist`，借 `AuthorizationExecuteWithPrivileges` 提权后实施系统级隐蔽监控。
- [[[sample] APT_GravityRAT_EnigmaMac_70454f17]] — 真实 Objective-See `GravityRAT.zip` 实测样本（`Enigma` `70454f1794ee`，17.0 MB），SpaceCobra 区域 APT 将木马封装为带 Tkinter 界面的安全加密聊天软件 `Enigma`（附反编译 `Enigma.py`），诱导安装后窃取浏览器凭据、密码库与本地文件回传 `download[.]enigma[.]net[.]in`。
