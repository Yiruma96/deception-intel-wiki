---
title: "[事件] 25个短命诱饵站下发gzip与Base64压缩无文件流式管道直喂osascript窃取钥匙串并植入持久远控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS办公与开发终端"
date: "2026-08"
hop: "Hop-103B"
ui_self_check: "Mac用户按短命伪验证网页提示在终端执行一行curl管道命令后，在初始阶段磁盘上未生成任何可执行文件落地触发杀软告警，内存流式解压的AppleScript已直接由osascript拉起密码弹窗洗劫钥匙串与会话Cookie并植入持久化远控。"
---

# [事件] 25个短命诱饵站下发gzip与Base64压缩无文件流式管道直喂osascript窃取钥匙串并植入持久远控案

## 0. §四.4 界面诱骗一句话自检
> Mac用户按短命伪验证网页提示在终端执行一行curl管道命令后，在初始阶段磁盘上未生成任何可执行文件落地触发杀软告警，内存流式解压的AppleScript已直接由osascript拉起密码弹窗洗劫钥匙串与会话Cookie并植入持久化远控。

## 1. 事件摘要与核心载体
MagicSword与Netskope联合披露2026年夏季macOS权限与凭据诱导链由“落地DMG/脚本文件”向**纯内存无文件流式执行（Fileless Streaming to `osascript`）**的关键跃迁：研究团队在短期内捕获多达**25个快速轮换销毁的短命诱饵域名**，页面诱导受害者将一行`curl ... | base64 -d | gunzip | osascript`形式的管道命令粘贴进Terminal运行；与先下载脚本到`/tmp`再执行`chmod +x`的传统方式不同，经gzip压缩与Base64编码的AppleScript加载器全程通过标准输入管道直接在内存中喂给苹果原生签名的`/usr/bin/osascript`执行——在整个初始窃取浏览器会话、Keychain钥匙串材料与加密钱包阶段保持零磁盘落地（Fileless），直至最后一步才写入持久化远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 批量轮换上线25个存活周期极短的伪验证诱饵站点规避传统URL信誉库封禁 → 2. 诱导Mac用户在终端粘贴执行`curl`结合`gzip`解压与`Base64`解码的流式管道单行命令 → 3. 载荷全程不落盘直接通过标准输入（stdin）流式注入系统原生`/usr/bin/osascript`解释器内存执行，绕过基于磁盘文件创建的静态防病毒钩子 → 4. 在内存中弹出密码诱导窗导出Keychain钥匙串、浏览器登录态与钱包数据，最后落地持久化远程访问控制组件

## 3. 权威披露原话与界面诱骗信号
> Netskope与MagicSword在2026年夏季分析指出，攻击者利用25个短命诱饵站下发经gzip压缩与Base64编码的AppleScript加载器，通过curl管道直接喂给osascript在内存中无文件（fileless）窃取钥匙串、浏览器会话与钱包数据后再建立持久化远控。

## 4. 3B Agent 端侧防御与检测要点
由于初始阶段零文件落盘使传统文件监控失效，端侧HSDR必须在进程创建层（`ES_EVENT_TYPE_AUTH_EXEC`）直接拦截`curl/wget`通过管道符连接`base64`/`gunzip`并将标准输入重定向至`/usr/bin/osascript`的无文件内存执行链。

## 5. 权威一手信源
- [June–August 2026 macOS Evolution: 25 Short-Lived Lures Piping Gzip+Base64 Fileless Stagers Directly to osascript - MagicSword / Netskope](https://www.magicsword.io/blog/how-magicsword-stops-clickfix-windows-macos-linux)
