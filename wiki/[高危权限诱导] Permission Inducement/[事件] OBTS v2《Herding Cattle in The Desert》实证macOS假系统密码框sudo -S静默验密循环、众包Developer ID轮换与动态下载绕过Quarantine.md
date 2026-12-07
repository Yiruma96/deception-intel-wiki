---
title: "[事件] OBTS v2《Herding Cattle in The Desert》实证macOS假系统密码框sudo -S静默验密循环、众包Developer ID轮换与动态下载绕过Quarantine"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-06"
hop: "Hop-135B"
ui_self_check: "OBTS v2实证约50%合法非App Store macOS应用会索要系统密码，使黑产假登录框极易得手，并通过echo PASSWORD | sudo -S静默验密保存口令，同时以众包Developer ID轮换与安装期动态拉取未签名载荷绕过Gatekeeper。"
---

# [事件] OBTS v2《Herding Cattle in The Desert》实证macOS假系统密码框sudo -S静默验密循环、众包Developer ID轮换与动态下载绕过Quarantine

## 0. §四.4 界面诱骗一句话自检
> OBTS v2实证约50%合法非App Store macOS应用会索要系统密码，使黑产假登录框极易得手，并通过echo PASSWORD | sudo -S静默验密保存口令，同时以众包Developer ID轮换与安装期动态拉取未签名载荷绕过Gatekeeper。

## 1. 事件摘要与核心载体
AiroAV安全研究员Zohar在Objective by the Sea v2发表演讲《Herding Cattle in The Desert》，量化揭示macOS商业化木马/流氓软件产业的三大核心诱骗与绕过范式：第一，约50%合法非App Store应用在安装时均会弹窗索要用户密码，这种高频习惯直接降低了macOS用户对假系统密码框的心理防备，恶意软件借此弹出高仿密码窗并在后台静默执行echo PASSWORD | sudo -S校验正确性后永久留存Root口令；第二，黑产通过众包囤积大量合法Developer ID证书轮换签名（平均单张证书在苹果吊销前可存活数天至数周）；第三，几乎所有样本都在安装过程中动态下载二阶段未签名载荷，借此指纹筛选目标并彻底绕过Gatekeeper对初始下载包的静态隔离检查。

## 2. 端侧交互行为链（4 阶段）
1. 恶意软件捆绑在常规下载或恐吓软件中，借助众包囤积的合法Developer ID签名通过Gatekeeper初检 → 2. 利用约半数非商店Mac应用均索要密码的用户惯性，弹出高仿原生系统管理员密码框 → 3. 后台通过sudo -S静默验证用户输入口令是否正确并保存明文Root密码用于持久化安装 → 4. 在安装过程中动态下载无com.apple.quarantine标记的未签名二阶段载荷绕过Gatekeeper

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v2指出约50%合法非商店Mac应用索要密码的习惯为假系统密码框提供了天然掩护，配合sudo -S静默验密、众包Developer ID轮换与安装期动态下载构成完整绕过链。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需重点捕获非交互式管道向sudo -S输入口令（尤其是紧接非苹果签名进程弹出密码框之后）的验密行为，并对安装器动态下载落盘并直接执行的未签名二进制实施阻断。

## 5. 权威一手信源
- [Herding Cattle in The Desert - OBTS v2](https://objectivebythesea.org/v2/talks/OBTS_v2_Zohar.pdf)
