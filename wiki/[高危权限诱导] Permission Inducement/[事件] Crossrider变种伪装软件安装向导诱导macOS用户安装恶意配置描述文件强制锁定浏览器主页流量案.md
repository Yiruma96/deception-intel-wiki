---
title: "[事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-04"
hop: "Hop-82B"
ui_self_check: "受害者在伪装Flash更新或免费工具的macOS安装器与系统偏好设置描述文件确认界面中，被完成组件配置话术诱导输入管理员密码安装恶意配置描述文件，导致Safari与Chrome主页被策略级锁死。"
---

# [事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装Flash更新或免费工具的macOS安装器与系统偏好设置描述文件确认界面中，被完成组件配置话术诱导输入管理员密码安装恶意配置描述文件，导致Safari与Chrome主页被策略级锁死。

## 1. 事件摘要与核心载体
Malwarebytes披露macOS广告与劫持木马Crossrider新变种在伪装安装器中下发系统配置描述文件，诱导用户授权安装后以企业管理策略强制锁定Safari与Chrome搜索主页并阻止修改。

## 2. 端侧交互行为链（4 阶段）
1. 网页弹窗伪造播放器更新或清理工具诱导下载运行macOS伪装安装向导 → 2. 安装流程诱导用户输入管理员密码并触发系统偏好设置描述文件安装确认 → 3. 将恶意Configuration Profile写入系统配置库获取管理员级浏览器托管权 → 4. 强制锁定Safari与Chrome启动主页与默认搜索引擎至劫持域名且灰化浏览器设置开关

## 3. 权威披露原话与界面诱骗信号
> However, the use of a configuration profile introduces a unique new method for maintaining persistence.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应拦截非企业管理软件调用profiles工具或引导安装篡改浏览器主页策略的配置描述文件。

## 5. 权威一手信源
- [New Crossrider variant installs configuration profiles on Macs | Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/04/new-crossrider-variant-installs-configuration-profiles-on-macs)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MacVX_BrowserHijackInstallerDMG_c0a0c4ca|[sample] macOS_MacVX_BrowserHijackInstallerDMG_c0a0c4ca（MacVX浏览器劫持安装器DMG实样：461KB伪装插件安装镜像诱导授权篡改浏览器配置与注入广告）]]（`sha256:c0a0c4ca87d1` · 本地实样已落盘）
