# Iru剖析PamStealer Intel架构Rust窃密木马（2026-09）：URL跳转直开完全磁盘访问设置页与EtherHiding剪贴板劫持链

- **追踪批次**：`Hop-189B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-09-29
- **§0 准入自检**：具备完整App/界面诱骗环节（PamStealer主动调用URLWithString:执行fda_open_privacy_allfiles直接拉起macOS系统设置“完全磁盘访问”面板诱导用户手动拨动开关，并叠加无需TCC权限的剪贴板加密地址劫持），具备四阶段交互链与端侧检测规则。

## 1. 机制与诱骗面综述

Iru于2026年9月深入剖析了Rust编写的macOS窃密木马PamStealer的Intel `x86_64`构建版本（该家族最初由Jamf Threat Labs披露）。面对macOS TCC隐私边界无法由进程自授权的限制，PamStealer内置`fda_open_privacy_allfiles`例程，通过`URLWithString:`直接打开“系统设置 -> 隐私与安全性 -> 完全磁盘访问（Full Disk Access）”面板，诱导键盘前的受害者手动开启开关；同时采用EtherHiding技术从区块链智能合约存储中读取加密配置，并部署无需密码与完全磁盘访问权限即可直接生效的剪贴板加密货币地址替换模块。

## 2. 端侧四阶段交互链

1. **诱骗植入与Rust载荷启动**：受害者被诱骗在Intel Mac上运行恶意`x86_64` Rust二进制PamStealer，载荷启动后通过公共区块链节点调用智能合约读取EtherHiding加密配置。
2. **URL Scheme直开完全磁盘访问面板**：为突破macOS TCC隐私保护，进程调用`fda_open_privacy_allfiles`经由`URLWithString:`直接弹出系统设置“完全磁盘访问”页面，诱使受害者手动勾选授权开关。
3. **无权限剪贴板加密地址劫持**：即便用户未授予完全磁盘访问权限或未输入登录密码，木马仍常驻监控剪贴板，一旦用户复制加密货币收款地址即瞬时替换为攻击者钱包地址。
4. **受保护数据窃取与链上资产流失**：授权完成后窃取受TCC保护的浏览器配置与敏感文件；受害者粘贴并确认链上转账后资金立即不可逆地转入攻击者地址。

## 3. 核心要点提炼

- 揭示macOS窃密木马应对TCC严格边界的典型双轨策略：一方面用系统设置URL直跳诱导手动开启Full Disk Access，另一方面用零权限剪贴板劫持兜底变现。
- 利用EtherHiding将C2/配置写入公链智能合约，使传统域名/IP封禁失效。
- 覆盖Intel `x86_64`架构表明攻击者仍在针对存量企业与个人Intel Mac持续编译适配。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对未公证或非常规来源的Rust Mach-O二进制执行Gatekeeper强校验，并在Endpoint Security层拦截非系统管理进程拉起TCC完全磁盘访问设置URI的行为。
- **HSDR（端侧行为检测）**：监测未知进程连续触发`URLWithString:`跳转`Privacy_AllFiles`、高频轮询`NSPasteboard`剪贴板并向公共RPC节点发起合约读取请求的复合链。
- **page-tagger（界面语义识别）**：结合macOS前台窗口上下文，识别由非信任进程自动拉起的“完全磁盘访问”授权页及配套诱导提示框。
- **3B Agent（端侧智能决策）**：当未知进程自动弹出“完全磁盘访问”设置页时主动拦截并向用户解释该权限等同于开放全盘隐私文件，同时在剪贴板地址发生非用户预期改写时弹窗警示。

## 5. 一手验证来源

- [PamStealer comes to Intel Macs: Analyzing the x86_64 build of a Rust macOS stealer - Iru](https://www.iru.com/blog/pamstealer)
