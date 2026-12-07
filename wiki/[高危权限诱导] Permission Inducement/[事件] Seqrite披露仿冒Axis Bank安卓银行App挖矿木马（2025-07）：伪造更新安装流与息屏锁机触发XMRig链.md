# Seqrite披露仿冒Axis Bank安卓银行App挖矿木马（2025-07）：伪造更新安装流与息屏锁机触发XMRig链

- **追踪批次**：`Hop-189A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2025-07-18
- **§0 准入自检**：具备完整App/界面诱骗环节（仿冒Axis Bank的“Axis Card”钓鱼站点与App，声明REQUEST_INSTALL_PACKAGES构造虚假更新重定向流掩护后台下载并执行XMRig），具备四阶段行为序列与端侧检测规则。

## 1. 机制与诱骗面综述

Seqrite于2025年7月披露一起仿冒印度知名银行Axis Bank的Android隐蔽挖矿与金融钓鱼活动。攻击者搭建钓鱼站点`getxapp[.]in`并通过WhatsApp等社交渠道传播名为“Axis Card”的恶意APK。样本声明`REQUEST_INSTALL_PACKAGES`权限营造“应用更新”假象以转移用户注意力，实则未执行合法安装，而是从GitHub、Cloudflare Pages及自建域名拉取AES加密二进制载荷，解密写入私有目录`d-miner`并赋予可执行权限，利用锁屏/解锁状态循环在设备息屏空闲时拉起8线程、占约2.3GB内存的XMRig门罗币挖矿进程。

## 2. 端侧四阶段交互链

1. **高仿银行站点与社交侧载**：受害者通过仿冒Axis Bank的钓鱼站`getxapp[.]in`或WhatsApp转发链接下载安装名为“Axis Card”的虚假银行卡管理APK。
2. **伪造更新流与权限掩护**：应用声明`REQUEST_INSTALL_PACKAGES`权限并展示假更新/跳转流程迷惑用户，实则在后台静默轮询多个硬编码托管地址下载加密载荷。
3. **AES解密落盘与私有目录执行**：将从GitHub/Cloudflare Pages或`uasecurity[.]org`拉取的载荷执行AES解密，写入应用私有存储`d-miner`并添加可执行位。
4. **锁屏状态触发持久挖矿**：监听设备锁屏与解锁状态切换，在息屏空闲期连接`pool.uasecurity.org`运行RandomX算法（8线程、约2.3GB内存），导致持续高负载发热与硬件损耗。

## 3. 核心要点提炼

- 借助知名银行卡服务品牌与虚假更新界面降低用户警觉，利用GitHub与Cloudflare Pages等合法托管服务隐匿载荷分发。
- 将挖矿触发条件精准绑定至“锁屏状态”，规避用户亮屏操作时的卡顿感知，隐蔽性显著高于常驻前台挖矿样本。
- 占用高达2.3GB RAM与8核CPU持续满载，极易引发电池鼓包与设备热损坏。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：拦截仿冒银行品牌且非官方签名的APK侧载，对声明`REQUEST_INSTALL_PACKAGES`却无对应商店来源的金融类应用强化静态与动态审查。
- **HSDR（端侧行为检测）**：捕获应用私有目录写入ELF可执行文件并调用`chmod +x`执行、且在息屏状态下突发多核CPU满载与矿池TLS外连的异常行为。
- **page-tagger（界面语义识别）**：识别仿冒银行卡办理/更新引导界面与虚假加载进度条，结合包名与官方银行白名单做视觉/文本冲突校验。
- **3B Agent（端侧智能决策）**：在检测到非官方银行App息屏后持续高耗电升温并连接矿池域名时，自动冻结后台进程并引导用户卸载。

## 5. 一手验证来源

- [Android Cryptojacker Disguised as Banking App Exploits Device Lock State - Seqrite](https://www.seqrite.com/blog/android-cryptojacker-disguised-as-banking-app-exploits-device-lock-state/)
