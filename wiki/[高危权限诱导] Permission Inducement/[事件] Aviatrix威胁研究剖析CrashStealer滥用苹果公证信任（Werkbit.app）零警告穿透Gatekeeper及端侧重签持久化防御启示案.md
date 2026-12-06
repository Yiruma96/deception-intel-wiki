---
title: "[事件] Aviatrix威胁研究剖析CrashStealer滥用苹果公证信任（Werkbit.app）零警告穿透Gatekeeper及端侧重签持久化防御启示案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-113B"
ui_self_check: "攻击者利用用户对“通过Apple公证（Notarized）即等于安全软件”的固有信任，借公证投放器Werkbit.app零警告跨过Gatekeeper，在本地校验密码后通过复制并自重签名自身建立跨重启持久化并AES-GCM加密外泄数据。"
---

# [事件] Aviatrix威胁研究剖析CrashStealer滥用苹果公证信任（Werkbit.app）零警告穿透Gatekeeper及端侧重签持久化防御启示案

## 0. §四.4 界面诱骗一句话自检
> 攻击者利用用户对“通过Apple公证（Notarized）即等于安全软件”的固有信任，借公证投放器Werkbit.app零警告跨过Gatekeeper，在本地校验密码后通过复制并自重签名自身建立跨重启持久化并AES-GCM加密外泄数据。

## 1. 事件摘要与核心载体
Aviatrix 威胁研究中心针对 2026 年 7 月爆发的 macOS 信息窃密木马 `CrashStealer` 发布了面向企业防御视角的攻击路径剖析。报告指出，该事件标志着 macOS 威胁演进的一个危险信号：黑产正系统性地将用户与操作系统对 **Apple 公证流程（Notarization）** 的信任转化为社工加速引擎——经由通过公证检查的 `Werkbit.app` 投放器绕过 Gatekeeper 拦截后，载荷伪装苹果内置崩溃报告组件弹出本地验密框获取开机密码，随即采用**“自我复制并重新代码签名（Copying and Re-signing Itself）”**机制在受害主机建立跨重启持久化，将扫荡所得的浏览器、加密钱包与密码管理器数据经 `AES-GCM` 强加密后隐蔽外传，证明企业 Mac 绝不能将 Gatekeeper 与公证当作单一防线，必须部署覆盖行为链与出口异常的纵深检测。

## 2. 端侧交互行为链（4 阶段）
1. **L0 借公证投放器Werkbit.app消解用户与Gatekeeper戒心**：利用有效 Developer ID 与公证票据实现首次运行免拦截穿透。
2. **L1 仿冒苹果内置组件本地验证开机密码**：以极微小的名称伪装冒充系统崩溃报告工具诱导输入登录凭据并完成本地有效性核验。
3. **L2 自我复制与本地重签名构建跨重启持久化**：为规避原始投放器吊销或清理，载荷在本地复制自身并重新签名固化持久化立足点。
4. **L4 AES-GCM加密打包外传突破传统明文DLP检测**：对浏览器、钱包与密码管理器敏感库实施端侧 AES-GCM 加密后外传，逃避网络层关键字审计。

## 3. 权威披露原话与界面诱骗信号
> Aviatrix 攻击路径研判强调，CrashStealer 通过公证投放器穿透 Gatekeeper、本地验密后自我复制重签持久化并以 AES-GCM 加密外泄，彻底打破了“有苹果公证即安全”的传统认知。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：对公证软件运行后在用户目录复制自身 Mach-O 并调用 `/usr/bin/codesign -f -s -` 执行本地临时重签名的持久化模式建立高危规则。
- **HSDR（高敏行为识别）**：监控非系统应用完成本地密码校验后随即批量读取密码管理器库、执行高熵 AES-GCM 压缩加密并向新注册境外域名外传的网络流。
- **3B Agent**：在端侧强化“公证仅代表证书未当场吊销、不代表行为无害”的动态风险评分，联动行为引擎阻断重签持久化链。

## 5. 权威一手信源
- [CrashStealer Attack Path Analysis: Exploiting Apple Notarization via Werkbit.app, Self-Resigning Persistence & AES-GCM Exfiltration - Aviatrix](https://aviatrix.ai/threat-research-center/crashstealer-macos-malware-uses-notarized-dropper-to-pass-gatekeeper-checks/)
