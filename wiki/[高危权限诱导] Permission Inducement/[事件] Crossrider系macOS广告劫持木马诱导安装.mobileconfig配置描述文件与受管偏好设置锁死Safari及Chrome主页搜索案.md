---
title: "[事件] Crossrider系macOS广告劫持木马诱导安装.mobileconfig配置描述文件与受管偏好设置锁死Safari及Chrome主页搜索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-02"
hop: "Hop-110B"
ui_self_check: "安装捆绑的伪装工具后，恶意软件在macOS上强行植入.mobileconfig配置描述文件与受管偏好设置（Managed Preferences），导致Safari和Chrome的主页与默认搜索引擎被灰置锁定，普通用户在浏览器内完全无法改回。"
---

# [事件] Crossrider系macOS广告劫持木马诱导安装.mobileconfig配置描述文件与受管偏好设置锁死Safari及Chrome主页搜索案

## 0. §四.4 界面诱骗一句话自检
> 安装捆绑的伪装工具后，恶意软件在macOS上强行植入.mobileconfig配置描述文件与受管偏好设置（Managed Preferences），导致Safari和Chrome的主页与默认搜索引擎被灰置锁定，普通用户在浏览器内完全无法改回。

## 1. 事件摘要与核心载体
Malwarebytes Labs 在对高度侵入式 macOS 广告与劫持软件（以 `Crossrider` 等家族为代表）的深度剖析中，揭示了攻击者滥用原本仅供企业 IT 管理员使用的 **`.mobileconfig` 配置描述文件（Configuration Profile）** 与 **受管偏好设置（Managed Preferences）** 实施持久化浏览器劫持的经典机制。受害者在被虚假播放器、清理工具或破解安装器诱导输入管理员密码后，恶意程序不仅动态从多台服务器拉取脚本，更直接在系统层安装恶意的 `.mobileconfig` 配置描述文件，强制接管并锁死 `Safari` 与 `Google Chrome` 的主页、新标签页及默认搜索引擎（指向攻击者控制的广告重定向与钓鱼搜索站）；由于系统将其识别为“管理员强制策略”，普通用户在浏览器设置界面无法修改，必须先定位并彻底删除该恶意描述文件与托管 `plist` 才能解除控制。

## 2. 端侧交互行为链（4 阶段）
1. **L0 捆绑安装器或假更新诱导提权**：通过下载站捆绑包或假播放器更新诱骗 Mac 用户运行安装器并输入本地管理员密码。
2. **L1 系统层植入.mobileconfig与受管偏好设置**：利用已获取的权限或诱导双击，在 macOS 植入恶意 `.mobileconfig` 配置描述文件及旧版兼容的 Managed Preferences 文件。
3. **L3 Safari与Chrome核心设置被策略锁死**：描述文件强制覆写并锁定两大浏览器的主页与默认搜索引擎，用户点击浏览器设置项呈灰色受管状态无法撤销。
4. **L4 持续搜索劫持与动态脚本二次变现**：所有搜索流量被长期导入黑产广告联盟与高风险诈骗页，且远端服务器可随时动态更换下发脚本升级为窃密木马。

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes Labs 指出，Crossrider 等现代 Mac 劫持软件借安装 .mobileconfig 配置描述文件与受管偏好设置把企业级管控能力武器化，将 Safari 与 Chrome 主页及搜索引擎永久锁死直至手动清除描述文件。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测安装包与脚本中包含 `profiles install` / `dscl` 写入受管偏好或内嵌针对 `com.apple.Safari` / `com.google.Chrome` `HomepageLocation`、`DefaultSearchProviderSearchURL` 的 `.mobileconfig` 载荷。
- **page-tagger（页面打标）**：拦截任何下载安装过程中提示“输入密码以安装浏览器安全配置描述文件”的非企业软件向导页。
- **HSDR + 3B Agent**：监控非受管个人 Mac 突然出现新增配置描述文件（尤其是修改浏览器主页/搜索策略项）并引导用户在“系统设置 -> 描述文件”中一键核验清除。

## 5. 权威一手信源
- [Mac Adware Installing Malicious .mobileconfig Configuration Profiles & Managed Preferences to Lock Safari & Chrome Settings - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2020/02/mac-adware-is-more-sophisticated-dangerous-than-traditional-mac-malware)
