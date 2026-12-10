# [事件] Trellix揭露高危仿冒杀毒软件站点目录（2024-05）：假Avast站点分发SpyNote安卓远控APK诱导链

* **攻击类型**：高危权限诱导 · 仿冒安全软件下载站与跨平台间谍/窃密木马侧载
* **活跃时间与地区**：2024 年 4 月中旬起由 Trellix Advanced Research Center 观测发现，2024 年 5 月 23 日公开披露 · 面向全球普通消费者与终端用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：仿冒 Avast、Bitdefender、Malwarebytes 与 Trellix 等主流安全品牌。核心涉事站点与载荷包括：`avast-securedownload.com`（分发 `Avast.apk`，SpyNote 家族，检出名 `Trojan.Android.SpyNote`，MD5：`6103676bd7647fdde675acd3ea9fb92f`，C2：`45.138.16.85:7544`）；`bitdefender-app.com`（分发 `setup-win-x86-x64.exe.zip` 内含 `setup-win-x86-x64.exe`，Lumma Stealer 家族，检出名 `Malware.Artemis`，MD5：`1a3657ef519e3d20930f400dd781dbb2`）；`malwarebytes.pro`（分发 `MBSetup.rar`，StealC 家族，检出名 `Gen:Variant.MSILHeracles`，MD5：`15d4539dfdbd297d19e859551e1ea648`，C2：`185.161.248.78`）；仿冒 Trellix 终端更新的 `AMCoreDat.exe`（Lumma Stealer 家族，检出名 `Trojan.GenericKD`，MD5：`a76529cfb85956fa07f896b957c34c34`，配套 `.shop`/`.pw` 轮换 C2 接口）。Android 端 `Avast.apk` 声明包安装/删除、短信/通话记录/通讯录/存储读取、录音、修改网络/Wi-Fi 状态及禁用锁屏等高危权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒主流杀毒官网与可信安全品牌引流

* **行为序列与强迫交互**：
  1. 攻击者批量搭建高度仿冒 Avast（`avast-securedownload.com`）、Bitdefender（`bitdefender-app.com`）与 Malwarebytes（`malwarebytes.pro`）官网外观的恶意托管站点，专门瞄准寻求设备安全防护的普通消费者。
  2. 另将伪装的 Windows 恶意程序命名为 `AMCoreDat.exe`，借用 Trellix 终端内容更新的合法外观降低目标警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：点击任意链接触发侧载与伪装安装包落地

* **行为序列与强迫交互**：
  1. 在假冒 Avast 站点上，受害者点击页面中的任意链接均会直接触发下载恶意安装包 `Avast.apk`，绕过正规应用商店完成侧载交付。
  2. 在面向 Windows 用户的同步分发渠道中，假 Bitdefender 站点投递双扩展名压缩包 `setup-win-x86-x64.exe.zip`；假 Malwarebytes 站点投递内含 Inno Setup、自述文件与多枚合法 DLL 的 `MBSetup.rar`，借拟真文件组合增强可信度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借杀毒软件伪装获取全量敏感权限与隐蔽执行

* **行为序列与强迫交互**：
  1. Android 受害者安装并运行 `Avast.apk` 后，该 SpyNote 载荷依托清单声明索取覆盖整机控制与隐私读取的高危权限集合，涵盖应用安装与卸载、短信、通话记录、通讯录、本地存储、设备状态、网络/Wi-Fi 控制、音频录制及禁用锁屏。
  2. 获得系统交互能力后，恶意软件监听屏幕唤醒状态与界面触控事件，并支持响应远端指令自动下发安装后续程序；Windows 端同期载荷则通过反调试校验、进程注入或分片释放机制规避静态查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧持续监控、挖矿与敏感数据外传

* **行为序列与强迫交互**：
  1. `Avast.apk`（SpyNote）在后台实施屏幕截图、环境录音、位置追踪与屏幕触控 X/Y 坐标矩阵记录（用于推算受害者在各类应用中的按键位置），同时附带加密货币挖矿能力，并将采集数据分类写入本地文件后回传至远控服务器。
  2. Windows 端的 Lumma Stealer 与 StealC 同步窃取设备硬件与运行进程信息、浏览器登录凭据、历史记录、Cookie、账户与 Steam 令牌、已保存银行卡信息及 Telegram 登录数据，压缩打包后外传至对应 C2 节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心战术抽象**：该系列仿冒站点行动集中体现**初始访问、执行与凭据窃取**三类核心阶段，通过安全软件品牌背书降低用户对高危权限与安装行为的心理防线。
* **Android 样本（SpyNote / `Avast.apk`）架构特征**：清单层集中申请包管理、通信录/短信读取、录音与锁屏禁用权限；逻辑层包含截屏回调、音频与触控坐标记录器、基于亮屏事件的远端安装触发机制及挖矿定位模块；远控服务器地址、端口、应用名与卸载控制项均经 Base64 编码硬编码于配置区。
* **Windows 样本（Lumma Stealer / StealC）对抗架构**：
  * `setup-win-x86-x64.exe`（Lumma）在入口点前利用 TLS 回调解码混淆字符串、执行调试器检测，并将载荷注入 Windows 系统遗留组件 `BitLockerToGo.exe` 隐匿运行。
  * `MBSetup.rar`（StealC）以 .NET 程序集加载经 AES 加密的资源载荷并唤醒 C++ 主体，主体采用异或方式隐藏 API 与 C2 配置，且通过按主机名与用户名生成的同步事件标识避免重复上传。
  * `AMCoreDat.exe`（Lumma）将代码分片分散写入 `%appdata%` 目录后再拼接重组为 AutoIt3 编译载荷，并检测 `avastui.exe` 进程实现遇安全环境主动退出。
* **端侧防御建议**：强制核验安全软件官方下载域名与商店签名，阻断非官方来源的仿冒安全 APK 及双扩展名安装程序，并依托运行时行为监控识别异常进程注入、分片落地与敏感凭据批量外联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A Catalog of Hazardous AV Sites – A Tale of Malware Hosting - Trellix](https://www.trellix.com/blogs/research/a-catalog-of-hazardous-av-sites-a-tale-of-malware-hosting)
