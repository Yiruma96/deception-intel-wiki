---
title: "[事件] Apple官方FDEFileVault载荷规范（FileVault2强制登录加密与移除载荷不可逆特性）：防范恶意强制加密锁盘"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-150B"
ui_self_check: "Apple开发者官方文档FDEFileVault明确将DeferForceAtUserLoginMaxBypassAttempts设为0可在下次登录时强迫用户开启FileVault2全盘加密，且特别提示“移除FileVault载荷并不会关闭FileVault加密”，揭示恶意配置一旦生效的不可逆持久化影响。"
---

# [事件] Apple官方FDEFileVault载荷规范（FileVault2强制登录加密与移除载荷不可逆特性）：防范恶意强制加密锁盘

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档FDEFileVault明确将DeferForceAtUserLoginMaxBypassAttempts设为0可在下次登录时强迫用户开启FileVault2全盘加密，且特别提示“移除FileVault载荷并不会关闭FileVault加密”，揭示恶意配置一旦生效的不可逆持久化影响。

## 1. 事件摘要与核心载体
Apple Developer官方《FDEFileVault》（com.apple.MCX.FileVault2）定义了通过配置描述文件或MDM强制开启macOS全盘XTS-AES 128加密的载荷参数：包括Defer延迟至登录时索要凭据、DeferForceAtUserLoginMaxBypassAttempts设为0即可在下一次登录界面彻底阻断跳过而逼迫用户开启加密、以及macOS 14+支持ForceEnableInSetupAssistant在开机设置助手即刻强开。文档特别警示两项关键事实：自macOS 10.15起手动安装须用户批准或受监管，且一旦开启加密，后续即便用户察觉异常删除了该描述文件，FileVault加密也不会随之关闭。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过流氓MDM或诱骗安装含com.apple.MCX.FileVault2 + FDERecoveryKeyEscrow组合载荷的配置描述文件，并将DeferForceAtUserLoginMaxBypassAttempts设为0 → 2. 受害者下次重启登录Mac时，系统界面强制要求输入登录密码开启FileVault且不允许跳过 → 3. 加密启动后恢复密钥被托管至攻击者控制端；即便受害者事后发现并移除描述文件，全盘加密状态依然保持不可逆生效 → 4. 端侧SG应对未知配置描述文件中出现com.apple.MCX.FileVault2载荷触发强阻断，防止恶意强制触发加密

## 3. 权威披露核心信号与界面诱骗机制
> Apple FDEFileVault载荷可通过DeferForceAtUserLoginMaxBypassAttempts=0在下次登录强制开启全盘加密，且事后移除描述文件亦不会自动关闭加密。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应将非企业受监管Mac落地com.apple.MCX.FileVault2描述文件列为高危不可逆配置劫持并阻断安装。

## 5. 权威一手信源
- [FDEFileVault | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/fdefilevault)
