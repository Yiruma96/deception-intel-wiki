# [事件] macOS Spotlight PostScript解析插件触发隐私内存泄露（TheEvilBit）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1 Spotlight PostScript 解析插件触发隐私内存泄露（TheEvilBit）  
> **漏洞/事件标识**：`TheEvilBit — macOS Spotlight PostScript Memory Leak` ｜ **公开日期**：2026-08-17 ｜ **采集批次**：`Hop 234B`（`v9.4.0`）

## 1. 核心机制与权限边界绕过分析
TheEvilBit（Iru 研究团队）披露 macOS Spotlight PostScript 解析插件中的内存越界读取与泄露漏洞：当用户仅下载或接收单个恶意构造的 PostScript 文档（甚至无需手动双击打开），后台自动触发的 Spotlight 索引解析即可泄露系统进程敏感内存，构成极低交互门槛的隐私旁路面。

## 2. 界面诱骗与交互利用面（§0）
零点击或仅需下载/预览单个普通文档附件，完全绕过 Gatekeeper 可执行文件拦截与 TCC 文件访问授权弹窗。

## 3. 端侧行为序列
1. 攻击者通过邮件附件、聊天文件或网页下载向目标 macOS 终端投递特制 PostScript 文件。
2. 文件落盘后触发 macOS 后台 Spotlight/QuickLook 索引器自动加载 PostScript 插件解析。
3. 解析器触发内存边界缺陷导致后台进程敏感内存信息泄露。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装正常商业排版稿、设计图或打印文档附件，用户无需运行任何安装程序即可触发解析。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 及时安装 Apple 安全更新，对 Spotlight 与 QuickLook 第三方及高危遗留格式解析插件实施更严格沙箱隔离。 |
| **HSDR（端侧检测响应）** | 监控 `mdworker`/Spotlight 解析进程在处理外部下载文档时出现异常崩溃、重复重启或异常内存读取告警。 |
| **page-tagger（界面识别）** | 对来自陌生发件人或未知网页自动下载的冷门 PostScript/EPS 文档附件实施前置拦截提醒。 |
| **3B Agent（端侧智能体）** | 检测到外部下载的非标准文档触发索引器异常行为时隔离该文件并阻断外传通道。 |

## 6. 一手来源与溯源证据
- [TheEvilBit (2026-08-17) — How a Single PostScript File Leaks Your Mac's Memory](https://theevilbit.github.io/posts/how-a-single-postscript-file-leaks-your-macs-memory/)
