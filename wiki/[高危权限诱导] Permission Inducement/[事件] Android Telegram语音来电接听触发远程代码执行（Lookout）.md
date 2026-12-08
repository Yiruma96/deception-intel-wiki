# [事件] Android Telegram语音来电接听触发远程代码执行（Lookout）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A6/A7 Telegram 语音来电接听交互触发远程代码执行  
> **漏洞/事件标识**：`Lookout / NebuSec — Telegram Android Voice Call RCE` ｜ **公开日期**：2026-10-30 ｜ **采集批次**：`Hop 232A`（`v9.3.0`）

## 1. 核心机制与权限边界绕过分析
Lookout 通告 NebuSec 披露的 Telegram for Android（`8.6.1` 至 `< 12.10.4`）高危远程代码执行漏洞：攻击者仅需使用普通账号向目标发起语音通话，受害者点击接听后即在语音协议处理层触发代码执行，从而直接继承通讯应用既有麦克风、存储与消息访问权限。

## 2. 界面诱骗与交互利用面（§0）
借由熟悉的即时通讯语音来电界面诱导目标点击“接听”，以极低交互门槛实现端侧权限接管。

## 3. 端侧行为序列
1. 攻击者伪装熟人、业务对接方或客服账号向目标发起 Telegram 语音来电。
2. 受害者在通讯应用来电界面点击接听，触发受影响版本的语音协议处理漏洞。
3. 恶意载荷在 Telegram 进程上下文中执行，直接继承其既有音视频与聊天记录权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装商务紧急通话或熟人语音来电界面，诱导目标在未核实身份时直接点击接听。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 强制升级 Telegram for Android 至 `12.10.4+`，并将隐私设置中的语音来电权限收敛至仅限联系人。 |
| **HSDR（端侧检测响应）** | 监测即时通讯进程在语音通话建立瞬间出现异常内存行为、子进程派生或非预期外连。 |
| **page-tagger（界面识别）** | 对陌生账号高频发起诱导接听语音通话或社工前置铺垫会话给出高风险提示。 |
| **3B Agent（端侧智能体）** | 在检测到旧版未修复通讯客户端收到陌生来电时提醒先升级或拦截异常调用链。 |

## 6. 一手来源与溯源证据
- [Lookout (2026-10-30) — Telegram for Android Voice Call Remote Code Execution Advisory](https://www.lookout.com/threat-intelligence/article/telegram-vulnerability-advisory)
