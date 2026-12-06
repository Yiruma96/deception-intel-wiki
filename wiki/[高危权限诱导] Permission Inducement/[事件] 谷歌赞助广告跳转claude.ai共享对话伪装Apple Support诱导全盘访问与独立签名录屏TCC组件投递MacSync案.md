---
title: "[事件] 谷歌赞助广告跳转claude.ai共享对话伪装Apple Support诱导全盘访问与独立签名录屏TCC组件投递MacSync案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-101B"
ui_self_check: "Mac用户搜索“如何在Mac安装Claude”点击Google赞助广告进入真实claude.ai域名下署名为“Apple Support”的公开共享对话，按指南运行安装命令并在弹出的TCC窗口授予完全磁盘访问与屏幕录制权限后，全套钱包与钥匙串被六阶段MacSync木马洗劫。"
---

# [事件] 谷歌赞助广告跳转claude.ai共享对话伪装Apple Support诱导全盘访问与独立签名录屏TCC组件投递MacSync案

## 0. §四.4 界面诱骗一句话自检
> Mac用户搜索“如何在Mac安装Claude”点击Google赞助广告进入真实claude.ai域名下署名为“Apple Support”的公开共享对话，按指南运行安装命令并在弹出的TCC窗口授予完全磁盘访问与屏幕录制权限后，全套钱包与钥匙串被六阶段MacSync木马洗劫。

## 1. 事件摘要与核心载体
Huntress安全运营中心拆解一起借力合法AI官方域名背书的六阶段`MacSync Stealer`与RAT深度权限诱导案：受害者在Google搜索“How to Install Claude on a Mac”并点击置顶赞助广告后，真实跳转至Anthropic官方`claude.ai`域名下的公开共享对话页（攻击者将对话显示昵称篡改为`Apple Support`，营造苹果与Anthropic联合发布安装指南的强权威假象）；用户按页面指南在Terminal执行命令拉起zsh加载器后，脚本先调用`osascript`配合TCC提示诱导用户为Terminal授予完全磁盘访问（Full Disk Access）并重启终端继承全盘读取特权，随后下发一枚专门单独签名的独立辅助Mach-O组件精准骗取单一TCC屏幕录制（Screen Recording）权限，并同步替换三款硬件钱包桌面伴侣应用骗取助记词。

## 2. 端侧交互行为链（4 阶段）
1. 投放Google搜索赞助广告劫持“Mac安装Claude”词条，跳入真实`claude.ai`域名下伪造昵称为`Apple Support`的公开共享对话页 → 2. 利用官方域名信任诱导用户在终端执行一行安装指令，拉起带API-Key门控的zsh后台守护与云端AppleScript窃密器 → 3. 弹出提示框引导用户向Terminal授予macOS完全磁盘访问（Full Disk Access）TCC特权并重启终端进程使越权生效 → 4. 释放一枚独立开发者签名的专用辅助二进制定向诱导授予屏幕录制（Screen Recording）TCC权限，并木马化三款硬件钱包桌面端盗取助记词

## 3. 权威披露原话与界面诱骗信号
> Huntress逆向报告披露，攻击者利用署名为Apple Support的claude.ai共享对话页投递六阶段MacSync攻击链：不仅诱导授予Full Disk Access重启Terminal提权，还专门编译一枚独立签名helper组件定向窃取Screen Recording屏幕录制TCC权限。

## 4. 3B Agent 端侧防御与检测要点
在page-tagger层对`claude.ai/share`等AI平台公开分享页内嵌`Apple Support`官方名义及`curl | zsh`终端安装块标注强社工欺诈告警，并在HSDR层阻断终端脚本诱导FDA授权后立即拉起陌生独立签名子二进制索取`kTCCServiceScreenCapture`录屏权限。

## 5. 权威一手信源
- [MacSync Stealer: How a Google Search for Claude Led to Full Disk Access & Dedicated Signed Screen Recording Helper - Huntress](https://www.huntress.com/blog/fake-claude-macsync)
