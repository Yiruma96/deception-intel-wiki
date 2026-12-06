---
title: "[事件] WeKnow广告木马弹出专用高仿系统认证窗骗密并遮屏植入配置描述文件锁死双浏览器策略案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-02"
hop: "Hop-86B"
ui_self_check: "受害者打开伪装升级包后看到专门仿造的系统身份认证密码框，输入密码后弹出全屏配置遮罩，后台将浏览器移出屏幕外自动点允许并写入恶意描述文件。"
---

# [事件] WeKnow广告木马弹出专用高仿系统认证窗骗密并遮屏植入配置描述文件锁死双浏览器策略案

## 0. §四.4 界面诱骗一句话自检
> 受害者打开伪装升级包后看到专门仿造的系统身份认证密码框，输入密码后弹出全屏配置遮罩，后台将浏览器移出屏幕外自动点允许并写入恶意描述文件。

## 1. 事件摘要与核心载体
Malwarebytes披露WeKnow关联广告木马下发专门用于钓鱼密码的独立小程序，弹出高仿macOS系统身份验证弹窗骗取明文管理员密码；获密后展开全屏遮挡界面掩护后台动作，一方面调用UI脚本把浏览器窗口移出可视屏幕区域自动点击启用恶意扩展，另一方面安装配置描述文件彻底锁死Safari与Chrome的主页和搜索策略。

## 2. 端侧交互行为链（4 阶段）
1. 伪装播放器升级安装器落地后首先拉取专用密码钓鱼小程序弹出高仿系统认证窗 → 2. 捕获用户输入的明文管理员密码并展示全屏正在配置组件遮罩层阻断用户观察 → 3. 利用自动化脚本将浏览器窗口移至屏幕坐标外自动点击确认安装恶意扩展 → 4. 凭借所获密码向系统植入配置描述文件锁死双浏览器主页与默认搜索引擎设置

## 3. 权威披露原话与界面诱骗信号
> The sole purpose of this app is to phish the user's password by displaying a fake authentication prompt. The profile that is installed locks the home page and search engine settings in both Safari and Chrome, preventing them from being changed by the user.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger识别非系统进程弹出的独立密码钓鱼窗、负坐标屏幕外窗口自动化点击以及未授权配置描述文件植入链。

## 5. 权威一手信源
- [Mac adware is more sophisticated and dangerous than traditional Mac malware](https://www.malwarebytes.com/blog/news/2020/02/mac-adware-is-more-sophisticated-dangerous-than-traditional-mac-malware)
