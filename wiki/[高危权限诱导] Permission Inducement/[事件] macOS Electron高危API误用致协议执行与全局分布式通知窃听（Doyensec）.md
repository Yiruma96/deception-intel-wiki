# [事件] macOS Electron高危API误用致协议执行与全局分布式通知窃听（Doyensec）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1 Electron `shell.openExternal` 协议执行与 `NSDistributedNotificationCenter` 全局通知窃听  
> **漏洞/事件标识**：`Doyensec — Electron APIs Misuse on macOS` ｜ **公开日期**：2021-02-16 ｜ **采集批次**：`Hop 237B`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Doyensec 深入剖析 macOS 平台 Electron 框架两类典型高危 API 误用：一是将不可信外部链接直接传入 `shell.openExternal()`，在 macOS 上等效于系统 `open` 命令，可被用于拉起本地危险协议处理器或文件执行；二是滥用 `systemPreferences` 底层订阅 `NSDistributedNotificationCenter`，在沙箱环境下仍可嗅探其他应用广播的系统分布式通知，侧漏用户行为与敏感状态。

## 2. 界面诱骗与交互利用面（§0）
用户在桌面客户端点击看似普通的超链接即可触发本地危险协议拉起，而后台分布式通知嗅探全程零 TCC 提示框。

## 3. 端侧行为序列
1. 攻击者向使用 Electron 框架的 macOS 客户端投递包含非 `http(s)` 危险协议的外部链接或注入脚本。
2. 客户端未校验协议白名单直接调用 `shell.openExternal()` 拉起本地敏感处理器，或借 `systemPreferences` 静默订阅系统通知。
3. 在规避常规沙箱拦截与隐私弹窗的情况下实现本地越权执行或跨应用行为情报收集。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装桌面聊天或文档中的普通外部超链接，诱导用户点击即触发跨协议本地执行。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 调用 `shell.openExternal()` 前必须强制白名单校验仅允许 `https://`/`http://` 协议；禁用非必要 `remote` 与全局通知订阅接口。 |
| **HSDR（端侧检测响应）** | 监控桌面 Electron 应用通过 `open` / LaunchServices 拉起非常规本地协议或批量订阅系统分布式通知。 |
| **page-tagger（界面识别）** | 对桌面客户端内出现的含 `file://`、`smb://` 或自定义本地执行协议的伪装超链接实施拦截。 |
| **3B Agent（端侧智能体）** | 阻断 Electron 桌面客户端响应外部链接唤起高危本地协议处理器或非预期可执行文件。 |

## 6. 一手来源与溯源证据
- [Doyensec (2021-02-16) — Electron APIs Misuse: An Attacker's First Choice](https://blog.doyensec.com/2021/02/16/electron-apis-misuse.html)
