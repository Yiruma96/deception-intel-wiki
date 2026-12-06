---
title: "[事件] Bundlore伪装播放器升级磁盘映像诱导右键绕过拦截与描述文件锁死搜索策略案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-02"
hop: "Hop-84B"
ui_self_check: "受害者在挂载定制磁盘映像后的窗口背景图示及伪造系统认证对话框中，被按指引右键打开以完成播放器升级的话术诱导绕过安全拦截并输入系统密码。"
---

# [事件] Bundlore伪装播放器升级磁盘映像诱导右键绕过拦截与描述文件锁死搜索策略案

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载定制磁盘映像后的窗口背景图示及伪造系统认证对话框中，被按指引右键打开以完成播放器升级的话术诱导绕过安全拦截并输入系统密码。

## 1. 事件摘要与核心载体
Bundlore变种借助伪造播放器升级页下发定制磁盘映像，利用背景图指引用户右键绕过拦截并骗取密码，静默写入恶意配置描述文件锁死浏览器搜索引擎设置。

## 2. 端侧交互行为链（4 阶段）
1. 伪造播放器升级页面诱导下载挂载定制磁盘映像 → 2. 映像背景图示引导用户右键打开绕过系统门禁拦截 → 3. 弹出伪造系统认证框骗取明文管理员密码 → 4. 以高权限静默安装配置描述文件锁死浏览器主页与搜索策略

## 3. 权威披露原话与界面诱骗信号
> The profile that is installed locks the home page and search engine settings in both Safari and Chrome, preventing them from being changed by the user until the profiles are removed.

## 4. 3B Agent 端侧防御与检测要点
监控终端自定义配置描述文件写入与提权弹窗调用行为，阻断非企业管理来源的浏览器策略锁定操作。

## 5. 权威一手信源
- [Mac adware is more sophisticated and dangerous than traditional Mac malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2020/02/mac-adware-is-more-sophisticated-dangerous-than-traditional-mac-malware)
- [TAU Threat Analysis: Bundlore (macOS) mm-install-macos - VMware](https://blogs.vmware.com/security/2020/06/tau-threat-analysis-bundlore-macos-mm-install-macos.html)
