# [事件] SC Media 报道 THost9 安卓 ADB 蠕虫远控链（2026-09）：单字节 XOR 加载 `tc9.dex`、预置凭证认证与无障碍驻留

- **追踪批次**：`Hop-185A`
- **涉及地区**：全球（2024 年 10 月至 2026 年持续活跃于暴露 ADB 设备与 Redroid 容器）
- **披露/更新时间**：2026-09-08
- **§0 准入自检**：符合 §0：完整披露 Dark Atlas 发现的 THost9（及早期变种 THost4）安卓远控与 ADB 蠕虫传播链，包含单字节 XOR + gzip 解压动态加载 `tc9.dex`、预置密钥材料认证传播以及无障碍服务驻留与反向 Shell 控制。

## 1. 机制与诱骗面综述

2026 年 9 月 8 日，SC Media 援引 Dark Atlas 与 Infosecurity Magazine 报道 Hagaseca 集群旗下的新型 Android 远控蠕虫 THost9（早期变种 THost4 可追溯至 2024 年 10 月）。THost9 在端侧利用混淆打包的 APK 加载器隐藏核心代码，运行时通过单字节 XOR 解码与 gzip 解压动态加载二阶段载荷 `tc9.dex`，提供 Shell 执行、文件传输、网络隧道与反向 Shell 访问，并结合无障碍服务维持终端控制；其最具扩散性的组件是内置 ADB 蠕虫模块，可主动扫描暴露 ADB 服务的 Android 手机与 Redroid 容器并使用预置认证材料自动登录植入自身。

## 2. 端侧四阶段交互链

1. **入口传播（ADB 蠕虫扫描与预置材料自动认证）**：内嵌 ADB 蠕虫持续扫描公网或局域网暴露的 ADB 服务，利用预置认证材料尝试建立连接并静默推送安装 THost9 APK。
2. **混淆解包（单字节 XOR + gzip 动态加载 `tc9.dex`）**：首阶段打包加载器在运行时对内嵌隐藏载荷执行单字节 XOR 解码与 gzip 解压，绕过静态查杀动态加载核心模块 `tc9.dex`。
3. **无障碍驻留与全权远控**：载荷借助无障碍服务与持久化机制稳固端侧控制，向操作员开放反向 Shell、文件系统读写与流量转发隧道。
4. **横向扩散与云端容器持久潜伏**：受感染设备随即加入扫描大军继续感染其他暴露 ADB 的手机与 Redroid 容器，形成持续自扩展僵尸网络。

## 3. 核心要点提炼

- **将传统无障碍 RAT 与主动 ADB 蠕虫合二为一**：不仅依赖社工侧载，更能针对开启无线调试/暴露 ADB 的终端自动横向感染。
- **轻量级单字节 XOR + gzip 即可有效掩盖核心 `tc9.dex`**：说明端侧必须监控 `DexClassLoader`/`InMemoryDexClassLoader` 动态加载行为而非仅靠静态查杀。
- **核心缓解三步闭环**：彻底关闭公网 ADB 暴露、定期审计已启用无障碍服务列表、清理受污染 Redroid 持久卷数据。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截包含单字节 XOR + gzip 动态解码释放 `tc9.dex` 特征及内置 ADB 扫描认证模块的异常 APK。
- **HSDR（高危行为动态审计）**：监测设备内非系统应用主动对外扫描 `5555` 端口发起 ADB 协议握手，以及动态加载内存 DEX 后建立反向 Shell 隧道的行为。
- **page-tagger（端侧界面意图分类）**：在端侧安全巡检中提示用户立即关闭非必要无线调试与陌生无障碍服务授权。
- **3B Agent（端侧多模态语义研判）**：关联动态加载 `tc9.dex`、ADB 横向扫描与无障碍驻留行为，自动判定为 THost9 蠕虫远控并阻断网络外联。

## 5. 一手验证来源

- [New Android RAT uses worm to target exposed ADB services - SC Media](https://www.scworld.com/brief/new-android-rat-uses-worm-to-target-exposed-adb-services)
