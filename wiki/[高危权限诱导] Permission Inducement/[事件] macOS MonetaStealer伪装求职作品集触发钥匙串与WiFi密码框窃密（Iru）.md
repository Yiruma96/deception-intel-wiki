# [事件] macOS MonetaStealer伪装求职作品集触发钥匙串与WiFi密码框窃密（Iru）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M4 MonetaStealer 伪装求职作品集触发钥匙串与 Wi-Fi 密码框循环窃密  
> **漏洞/事件标识**：`Iru — MonetaStealer macOS Infostealer` ｜ **公开日期**：2026-01-14 ｜ **采集批次**：`Hop 236B`（`v9.5.0`）

## 1. 核心机制与权限边界绕过分析
Iru 披露 2026 年初 VirusTotal 零检出的新型 macOS 窃密器 **MonetaStealer**：以 PyInstaller 打包并伪装为求职“作品集（Portfolio）”应用诱骗招聘或从业者运行，落地后批量扫描 `Documents`/`Desktop`/`Downloads` 与加密钱包助记词、调用 `pbpaste` 窃取剪贴板与 `~/.ssh` 私钥，并通过 `security dump-keychain` 与 `security find-generic-password` 循环触发原生钥匙串/Wi-Fi 密码授权弹窗迫使用户放行。

## 2. 界面诱骗与交互利用面（§0）
借助伪装求职者作品集界面建立社交信任，运行后借系统原生钥匙串密码弹窗轰炸迫使用户输入密码点击“始终允许”。

## 3. 端侧行为序列
1. 受害者下载并打开伪装求职作品集的 PyInstaller 封装 Mach-O 二进制。
2. 载荷静默抓取 Chrome 历史/密码/Cookie、SSH 私钥、剪贴板内容及钱包助记词。
3. 循环调用系统 `security` 工具弹出原生钥匙串与 Wi-Fi 密码访问提示框，将窃得数据打包经 Telegram 机器人外传。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 以“应聘者交互式作品集演示程序”诱导打开，随后借连续弹出的原生钥匙串验证框催促用户放行。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止运行未公证且内嵌 PyInstaller 字节码的伪装文档/作品集应用，拦截异常进程批量调用 `security dump-keychain`。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控非系统进程短时间内循环调用 `security find-generic-password`、`pbpaste` 并访问 `api.telegram.org`。 |
| **page-tagger（界面识别）** | 识别招聘沟通场景中诱导下载可执行“作品集/简历演示器”的社工钓鱼话术与高危附件。 |
| **3B Agent（端侧智能体）** | 发现低信誉桌面应用连续触发钥匙串密码框并打包 `~/Desktop` 敏感压缩包外传时立即阻断。 |

## 6. 一手来源与溯源证据
- [Iru (2026-01-14) — Analyzing the MonetaStealer macOS Threat](https://www.iru.com/blog/monetastealer-threat)
