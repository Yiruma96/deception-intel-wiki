---
title: "[事件] Sophos深度拆解AMOS规模化窃密链：循环索密经dscl核验落盘隐藏.pass并替换Ledger与Trezor硬件钱包应用案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS个人与企业终端"
date: "2026-05"
hop: "Hop-107B"
ui_self_check: "Mac用户受社工诱导运行引导脚本后屏幕反复弹出密码框直至交出真密码——脚本瞬间调用dscl本地核验无误并将明文密码存入/Users/<用户名>/.pass隐藏文件，同步植入伪装com.finder.helper.plist的系统级守护项并替换本机Ledger Wallet与Trezor Suite硬件钱包应用骗取助记词。"
---

# [事件] Sophos深度拆解AMOS规模化窃密链：循环索密经dscl核验落盘隐藏.pass并替换Ledger与Trezor硬件钱包应用案

## 0. §四.4 界面诱骗一句话自检
> Mac用户受社工诱导运行引导脚本后屏幕反复弹出密码框直至交出真密码——脚本瞬间调用dscl本地核验无误并将明文密码存入/Users/<用户名>/.pass隐藏文件，同步植入伪装com.finder.helper.plist的系统级守护项并替换本机Ledger Wallet与Trezor Suite硬件钱包应用骗取助记词。

## 1. 事件摘要与核心载体
Sophos X-Ops团队在2026年5月发布的《Why AMOS Matters》专题逆向报告中完整梳理了当代`Atomic macOS Stealer (AMOS)`从交互骗密到长期驻留的标准化主机侧取证链条：引导脚本落地后首先通过`osascript`查询`system_profiler`与`ioreg IOPlatformUUID`识别规避虚拟化沙箱，随后进入死循环密码弹窗直逼受害者输入系统密码——使用`dscl . -authonly`本地静默校验通过的瞬间，直接将明文密码写入隐藏文件**`/Users/<username>/.pass`**供后续特权动作随时复用；紧接着依据配置开关（`CONFIG_STEAL_FINDER`、`CONFIG_STEAL_NOTES_API`、`CONFIG_STEAL_HISTORY`）在`/tmp/`暂存目录归档导出钥匙串、备忘录媒体附件及主流浏览器IndexedDB扩展存储，将正版**`Ledger Wallet`与`Trezor Suite`**桌面端替换为带毒克隆版骗取硬件钱包助记词，并注册root属主的`/Library/LaunchDaemons/com.finder.helper.plist`实现跨重启持久化。

## 2. 端侧交互行为链（4 阶段）
1. 社工诱导用户在Terminal拉起引导脚本，先经`osascript`调用`system_profiler`排查虚拟机沙箱环境 → 2. 循环弹出密码输入框直至捕获通过`dscl . -authonly`校验的真实开机口令，立即将明文密码落盘至`/Users/<username>/.pass` → 3. 按`CONFIG_STEAL_NOTES_API`等开关搜刮钥匙串、备忘录与浏览器库（用`ditto`压缩外传），并将本机Ledger与Trezor硬件钱包伴侣应用替换为高仿盗币克隆版 → 4. 借已缓存的管理员密码向`/Library/LaunchDaemons/com.finder.helper.plist`写入root级守护进程拉起隐藏`.mainhelper`持久控制主机

## 3. 权威披露原话与界面诱骗信号
> Sophos X-Ops在2026年5月的技术剖析指出，AMOS通过死循环密码提示配合dscl . -authonly验证后将明文密码存入/Users/<username>/.pass，按配置提取备忘录与钥匙串、植入伪造的Ledger与Trezor应用，并通过/Library/LaunchDaemons/com.finder.helper.plist维持root级驻留。

## 4. 3B Agent 端侧防御与检测要点
将Sophos提炼的五大高置信度主机侧取证指纹直接固化为HSDR实时拦截规则：（1）`dscl . -authonly`后紧随创建用户主目录点前缀隐藏密码文件（`.pass`）；（2）非苹果进程创建`com.finder.helper.plist`守护项；（3）篡改`/Applications/Ledger Live.app`或`Trezor Suite.app`签名包结构。

## 5. 权威一手信源
- [Why AMOS Matters: dscl Password Validation to .pass, Fake Ledger/Trezor Apps & com.finder.helper.plist LaunchDaemon - Sophos X-Ops](https://www.sophos.com/en-us/blog/why-amos-matters-the-macos-malware-stealing-data-at-scale)
