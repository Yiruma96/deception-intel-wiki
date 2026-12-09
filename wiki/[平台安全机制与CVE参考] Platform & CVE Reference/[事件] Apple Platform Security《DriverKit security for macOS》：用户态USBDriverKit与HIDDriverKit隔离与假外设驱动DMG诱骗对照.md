# [事件] Apple Platform Security《DriverKit security for macOS》：用户态USBDriverKit与HIDDriverKit隔离与假外设驱动DMG诱骗对照

* **攻击类型**：高危权限诱导 / 假冒硬件外设驱动诱导与 macOS 用户态驱动规范背离分析（依据 Apple 官方 `DriverKit` 安全规范，对照现代外设驱动基于 `System Extensions` 用户态运行、无需安装器且随宿主 App 移入废纸篓自动清理的机制，识别假驱动 DMG 索要终端执行与管理员特权的诱骗特征）
* **活跃时间与地区**：覆盖现代 macOS `DriverKit` 与 `System Extensions` 替代传统内核扩展（kext）演进阶段 · 全球范围（原文为 Apple 官方平台安全文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple macOS 用户态驱动安全架构（`DriverKit` 框架提供的用于 I/O 服务、设备匹配、内存描述符及调度队列的 `C++` 类与 I/O 专用基础类型、`USBDriverKit`、`HIDDriverKit`、`System Extensions` 安装升级框架、用户态无特殊安装特权运行及拖拽宿主 App 至废纸篓自动清除机制）；对抗对象为伪装成打印机、显卡、蓝牙、声卡或耳机驱动更新包的恶意 DMG 安装器（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借外设硬件驱动检索场景引流下载恶意 DMG 安装包

* **行为序列与强迫交互**：
  1. 受害者在连接新购置的打印机、外置声卡、扩展坞、蓝牙耳机或排障显示适配问题时，通过搜索引擎查找对应外设驱动程序，误入恶意 SEO 优化的仿冒站点或广告落地页。
  2. 恶意站点向受害者分发伪装为“外设驱动安装程序”或“驱动修复工具”的恶意 `.dmg` 磁盘映像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：背离 DriverKit 无安装器与用户态规范，诱导终端执行或高危授权

* **行为序列与强迫交互**：
  1. 根据 Apple《DriverKit security for macOS》官方规范，现代 macOS 设备驱动应基于 `DriverKit`（及其子类框架如 `USBDriverKit`、`HIDDriverKit`）与 `System Extensions` 框架构建：**直接运行在用户态（user space）而非内核扩展（kernel extensions）**，从而降低内核崩溃风险并收窄系统攻击面。
  2. 正规 `DriverKit` 驱动**完全不需要传统安装器（installers aren't necessary）**，用户仅需下载宿主 App，系统扩展仅在需要时启用，**安装过程不要求特殊特权（won't require special privileges required for installation）**，且采用 `System Extensions` 框架统一完成安装与升级。
  3. 与上述官方标准生命周期截然相反，假驱动 DMG 在挂载后往往不包含合规的 `System Extensions` / `DriverKit` 宿主 App，而是伪造传统安装向导或图文提示，诱骗用户在 `Terminal`（终端）中粘贴执行恶意命令（如远程拉取脚本），或在自绘认证框中输入管理员 `sudo` 密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用“装驱动必须最高权限”认知误区扩权至全盘访问与辅助控制

* **行为序列与强迫交互**：
  1. 许多用户仍保留旧版内核扩展（kext）或传统桌面系统的固有认知，误以为硬件外设驱动必须获取系统最高管理员权限、甚至修改底层安全策略才能正常工作。
  2. 恶意安装器借此心理盲区，在骗取终端执行或系统密码后，进一步引导受害者前往“系统设置”手动授予无关的“完全磁盘访问”（Full Disk Access）或“辅助功能”（Accessibility）等高危 TCC 权限，企图彻底绕过用户态隔离边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全面窃密控端及突破“移入废纸篓自动清理”防线

* **行为序列与强迫交互**：
  1. 依据 Apple 官方机制，正规基于 `DriverKit` 与 `System Extensions` 的外设驱动在用户将捆绑它的宿主 App 拖入废纸篓（`Trash`）时，系统会自动移除对应驱动扩展，不留系统级隐患。
  2. 而受害者一旦在假驱动诱骗下运行终端载荷或授予特权，窃密木马便脱离系统扩展生命周期管控，借助后台驻留项持久化运行并窃取浏览器数据、钥匙串凭据与本地敏感文件，常规删除 DMG 或宿主图标已无法彻底清除威胁。端侧防御应依据“宣称外设驱动却不走 `DriverKit`/`System Extensions`、反而索要终端命令执行或高危 TCC 权限”这一机制背离特征实施精准拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DriverKit security for macOS - Apple Support](https://support.apple.com/guide/security-pdf/driverkit-security-seca48c92d43/web)
