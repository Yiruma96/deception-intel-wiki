---
title: "[事件] Hovdy（AsTHT）冷启动假认证损坏报错单按钮胁迫macOS管理员密码与静默截屏"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-06"
ui_self_check: "受害者在 macOS 运行混淆脚本 Hovdy.scpt 后，冷启动 0 步即被带挂锁图标的虚假文件损坏与认证错误弹窗（An authentication error has occurred. The file could not be repaired!）剥夺取消出口，被迫输入管理员密码授权提权并遭静默全屏截屏与守护进程持久化。"
---

# [事件] Hovdy（AsTHT）冷启动假认证损坏报错单按钮胁迫macOS管理员密码与静默截屏

## 0. §四.4 界面诱骗一句话自检
> 受害者在 macOS 上运行经 XOR 混淆的 `Hovdy.scpt` 后，零业务冷启动即被挂载系统挂锁图标的假故障弹窗（`"An authentication error has occurred. The file could not be repaired!"`）逼迫点击唯一按钮并输入管理员密码授予提权，随后后台以伪造系统守护进程持久化并持续静默截屏。

## 1. 事件摘要与核心载体
`Hovdy`（亦称 `OSX/Hovdy-A`、`AsTHT`）是 macOS 端“冷启动 0 步假报错胁迫门控（行为 3）”的代表性典型个案。载体为 `57,747` B 混淆 AppleScript（`Hovdy.scpt`），借助自定义 XOR 解密函数 `defuxor()` 隐匿大部分引导文本，并盗用系统挂锁与软件更新图标制造官方故障修复假象，得手后调用静默截屏命令与系统守护进程持久化窃密。

## 2. 端侧交互行为链（4 阶段）
1. **伪装附件/文档投递**：经钓鱼邮件或下载站诱导运行伪装文件/脚本 `Hovdy.scpt`。
2. **冷启动 0 步假故障恐吓**：跳过任何正常主业务界面，直接弹出 `"An authentication error has occurred. The file could not be repaired!"` 制造文件损坏焦灼感，彻底取消“跳过/暂不”按钮。
3. **挂锁单按钮强迫索密提权**：以系统挂锁图标与隐藏密码输入框仅提供 `{"OK"}` 按钮诱导输入管理员密码，触发管理员提权与高危操作。
4. **假更新重启掩护与持续监控**：展示仅含 `{"Restart"}` 按钮的伪软件更新提示窗掩护，后台写入仿冒系统名的 `LaunchDaemons/com.apple.syslogd.plist`、`LaunchDaemons/ssh.plist`，并持续调用 `screencapture -xmC` 静默截屏与扫描 `/Documents/`。

## 3. 权威披露原话与界面诱骗信号
> 实测脚本提取原话：`"An authentication error has occurred. The file could not be repaired!"`
> 交互控件原话：`buttons {"OK"} default button "OK" with hidden answer`；`with icon software_update_icon ... buttons {"Restart"} default button "Restart"`。

## 4. 3B Agent 端侧防御与检测要点
- **冷启动零业务报错门控一档稳检**：新启动的非系统进程在零主界面下直接弹出文件损坏/认证出错恐吓 + 无取消按钮 + 隐藏密码输入或跳转系统隐私设置，UTG 状态机层即可高置信拦截。
- **破除静态 XOR 混淆**：`defuxor()` 虽能绕过静态文本匹配，但运行期弹窗必在窗口树中以明文呈现，凸显常驻运行期 `page-tagger` + 3B Agent 的核心防御价值。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Hovdy (AsTHT)` / `Hovdy.scpt` | `a1027a250677110c...` | 冷启动假报错原话 `An authentication error has occurred. The file could not be repaired!` + `defuxor` 混淆 + 单按钮挂锁索密 + `screencapture -xmC` | [查看完整逆向](./samples/%5Bsample%5D%20Hovdy_Hovdy.scpt_a1027a25.md) |

## 5. 权威一手信源
- [Sophos Threat Analysis: OSX/Hovdy-A Detailed Analysis](https://www.sophos.com/en-us/threat-center/threat-analyses/viruses-and-spyware/OSX~Hovdy-A/detailed-analysis.aspx)
- [Objective-See macOS Malware Collection: Hovdy (AsTHT)](https://objective-see.org/malware.html)
