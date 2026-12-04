---
title: "[总览] APT 典型链条、诱导话术与手法孵化清单"
category: "APT攻击"
schema_version: v2.2
status: active
tags:
  - APT总览
  - 手法孵化池
  - 3B-Agent话术库
---

# [总览] APT 典型链条、诱导话术与手法孵化清单

> **架构定位（SCHEMA v2.2）**：
> 1. **统一命名**：凡涉及 APT 组织或国家级/商业间谍定向攻击的实案，文件前缀统一命名为 `[APT] <事件名>.md`。
> 2. **物理不冲突原则**：能明确归入现有 4 类手法（金融欺诈 / 高危权限诱导 / 密码框诱导 / ClickFix 命令诱导）的 APT 实案，仍保留在对应手法目录中，并在此处通过双链统一索引。
> 3. **手法孵化收容池**：本目录 `[APT攻击] APT Campaigns/` 专门收容**现有 4 类手法覆盖不全的 APT 攻击**。当某类手法积累至 **≥10–15 篇典型实案** 且具备独立端侧检测范式时，经审核即可正式孵化晋升为新的顶层手法目录。

## 一、本目录收容的 APT 实案（共 18 篇 · 待孵化新手法池）

- [[[APT] Andariel（Onyx Sleet）劫持企业内部更新与医疗勒索筹资间谍链]]
- [[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]]
- [[[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载]]
- [[[APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒]]
- [[[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵]]
- [[[APT] Earth Lusca（TAG-22）假新闻水坑弹窗与涉政专家压缩包诱骗]]
- [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]]
- [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]
- [[[APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX]]
- [[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]]
- [[[APT] Paragon Graphite借WhatsApp群组恶意PDF与iMessage零点击间谍软件]]
- [[[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载]]
- [[[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件]]
- [[[APT] Salt Typhoon（Earth Estries）电信骨干路由器改装与凭证窃取潜伏]]
- [[[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗]]
- [[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]
- [[[APT] TriangleDB（Operation Triangulation）iMessage零点击内存级iOS间谍框架]]
- [[[APT] XZ Utils（CVE-2024-3094）长周期社工施压开源维护者植入sshd后门案]]

## 二、分散在现有 4 大手法目录中的 `[APT]` 实案双链索引

### [ClickFix命令诱导] ClickFix Inducement（2 篇）
- [[[APT] 朝鲜APT虚假面试与仿冒会议软件命令执行诱骗]]
- [[[APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案]]

### [密码框诱导] Credential Phishing（3 篇）
- [[[APT] Signal与WhatsApp已关联设备（Linked Devices）二维码与URI劫持]]
- [[[APT] Star Blizzard（ColdRiver）长期冒充学者Evilginx与WhatsApp钓鱼]]
- [[[APT] Storm-2372（Midnight Blizzard）微软OAuth Device Code设备码钓鱼]]

### [高危权限诱导] Permission Inducement（10 篇）
- [[[APT] APT-C-23（Arid Viper）伪装加密聊天与邀请码商店SpyC23间谍软件]]
- [[[APT] DarkHotel 高端酒店Wi-Fi实名识别与假软件更新弹窗狙击高管]]
- [[[APT] Flax Typhoon（Ethereal Panda）SoftEther VPN伪装系统进程持久化]]
- [[[APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件]]
- [[[APT] LianSpy 伪装支付宝与系统服务滥用Yandex Disk截屏窃密Android间谍软件]]
- [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]
- [[[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索]]
- [[[APT] Transparent Tribe（APT36）恋爱蜜罐诱装Android间谍软件CapraRAT]]
- [[[APT] ValleyRAT（Winos 4.0 银狐）假税务稽查与单字节篡改签名内核Rootkit]]
- [[[APT] 银狐SilverFox与ValleyRAT假税务稽查与仿冒办公软件财务U盾盗刷]]

## 三、候选新手法目录孵化观察表（定期审核）

| 候选手法方向 | 代表机制与载体 | 当前收容数 | 晋升审核状态 |
| :--- | :--- | :---: | :--- |
| **长周期养号与定向武器化载体** | 参见上方收容列表 | 13 | **已达孵化审核阈值（≥10 篇，建议审核是否独立建目录）** |
| **Zero-Click / 1-Click Exploit Delivery** | 参见上方收容列表 | 3 | 观察孵化中（目标 ≥10 篇） |
| **零点击与1-Click漏洞利用链** | 参见上方收容列表 | 1 | 观察孵化中（目标 ≥10 篇） |
| **零点击与边界潜伏渗透** | 参见上方收容列表 | 1 | 观察孵化中（目标 ≥10 篇） |

## 四、APT 高阶定向诱导话术图谱（供 3B Agent 微调与提示词锚点）

- **朝鲜系（Lazarus / BlueNoroff / Kimsuky / APT37 / Andariel）**：高薪国防/Web3 猎头面试发加密包与带毒编程题（Dream Job / Contagious Interview）、深度伪造高管 Zoom 音频故障（ClickFix）、无毒破冰智库约稿转 HWP/LNK、涉朝论坛 LNK+云盘 C2、伪装韩国实用工具上架商店。
- **东欧/俄语系（APT28 / APT29 / Star Blizzard / Sandworm）**：欧洲外交品酒会邀请 `wine.zip` 侧载、Webmail XSS 阅读即触发、长期冒充学者转 Evilginx/WhatsApp、微软 OAuth Device Code 假会议 ID、Signal 假群邀请偷换 `sgnl://linkdevice` 二维码。
- **南亚与中东系（SideWinder / Transparent Tribe / Patchwork / Bitter / APT-C-23 / MuddyWater / OilRig）**：海事/国防/使馆公文 DOCX 远程模板注入 RTF/CHM 漏洞、国际学术会议邀请 LNK+VLC 侧载、恋爱蜜罐诱装山寨聊天 APK（CapraRAT/SpyC23）、被盗机构邮箱诱装合法 RMM（Atera/SimpleHelp）。
- **东亚与供应链定向（Mustang Panda / Earth Lusca / APT41 / Flax Typhoon / DarkHotel / XZ Utils / 银狐）**：外交公文 ZIP 白加黑侧载、假新闻水坑弹窗、高端酒店 Wi-Fi 实名推送假更新、窃取签名证书官方更新投毒、开源维护者长周期社工施压、税务稽查+篡改签名内核驱动。
