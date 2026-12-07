# [事件] The Hacker News 报道 ClickFix 投放 macOS Go 窃密木马（2026-08）：假系统错误密码弹窗与六币种 `DRAIN` 渐进抽干链

- **追踪批次**：`Hop-180B`
- **涉及地区**：全球（macOS 桌面与加密资产用户）
- **披露/更新时间**：2026-08-07
- **§0 准入自检**：符合 §0：完整包含 ClickFix 诱导粘贴终端命令、Bash 架构探测拉取 Go 编写 Mach-O 载荷、以“意外系统错误/修复受损系统文件”为由弹出假系统密码框提权窃取 iCloud 钥匙串及多币种渐进抽干链。

## 1. 机制与诱骗面综述

2026 年 8 月 7 日，The Hacker News 报道 Huntress 捕获的新型 ClickFix 投递 macOS Go 窃密木马活动。攻击始于网页诱导用户将 ClickFix 命令粘贴至 Terminal 执行，触发 Bash 探测脚本按主机 CPU 架构精准拉取对应 Go 编译的 Mach-O 载荷。载荷除窃取浏览器保存密码、Apple iCloud Keychain 与缓存凭据外，还会以“意外系统错误（unexpected system error）”需修复受损系统文件为借口弹出假系统密码框诱骗输入管理员凭据，并内置罕见的 `DRAIN` 渐进抽干例程——支持对 BTC、LTC、DOGE、XMR、ETH 与 XRP 六种加密钱包按比例缓慢抽离或全额转移资产以延缓受害者察觉。

## 2. 端侧四阶段交互链

1. **入口诱骗（ClickFix 粘贴至 Terminal）**：受害者在伪造人机验证或故障修复页复制恶意命令并粘贴到 macOS Terminal 运行，直接绕过浏览器下载隔离检查。
2. **架构自适应载荷拉取（Bash Profiler → Go Mach-O）**：首段 Bash 脚本采集详尽硬件与系统信息，自动匹配 Intel 或 Apple Silicon 架构下载对应的 Go Mach-O 窃密载荷。
3. **假系统错误密码框提权**：恶意程序弹出伪造系统提示，谎称发生“unexpected system error”需要输入系统密码以恢复受损系统文件，借此骗取明文登录口令并解锁 Apple Keychain 与浏览器凭据库。
4. **六币种 `DRAIN` 渐进式钱包抽干**：除批量外传浏览器密码、iCloud 钥匙串与缓存凭据外，内置 `DRAIN` 模块检查 Bitcoin、Litecoin、Dogecoin、Monero、Ethereum 与 XRP 钱包余额，可选择仅转走部分资金缓慢蚕食或一次性清空至攻击者地址。

## 3. 核心要点提炼

- **“意外系统错误/修复受损文件”成为高转化假密码框话术**：迎合 ClickFix 原本的“修复故障”心理预期，让受害者顺理成章交出管理员密码。
- **罕见支持“非全额缓慢抽干”的 `DRAIN` 钱包窃取**：针对六大主流加密币种分别实现抽干逻辑，可小额分批转移以规避账户归零后的即时告警。
- **按 CPU 架构动态下发 Go Mach-O 降低静态检出率**：避开传统单一脚本载荷特征，结合原生编译二进制扩大跨代 Mac 兼容性。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：提取 Go Mach-O 样本中针对六币种钱包的 `DRAIN` 函数符号特征，以及“unexpected system error”假授权弹窗字符串指纹。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控 Terminal 执行 Bash 探测后下载未知 Mach-O 落地运行，并紧随拉起仿冒系统错误密码框、读取 Keychain 与桌面加密钱包目录的异常进程树。
- **page-tagger（端侧界面意图分类）**：在浏览器端拦截 ClickFix 终端修复指令页；在桌面端标记由非系统原生二进制发起的“修复受损系统文件请输入密码”伪造弹窗。
- **3B Agent（端侧多模态语义研判）**：关联“终端粘贴来源 + 陌生 Go 进程弹窗索要系统密码 + 读取多币种钱包文件”三段上下文，即刻判定为窃密抽干木马并阻断进程。

## 5. 一手验证来源

- [ClickFix Attacks Deliver macOS Stealer That Can Drain Crypto Wallets - The Hacker News](https://thehackernews.com/2026/08/clickfix-attacks-deliver-macos-stealer.html)
