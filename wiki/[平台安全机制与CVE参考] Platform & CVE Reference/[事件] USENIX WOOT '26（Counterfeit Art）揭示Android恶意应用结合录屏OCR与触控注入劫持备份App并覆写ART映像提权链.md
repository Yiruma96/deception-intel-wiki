# [事件] USENIX WOOT '26（Counterfeit Art）揭示Android恶意应用结合录屏OCR与触控注入劫持备份App并覆写ART映像提权链

* **攻击类型**：跨应用 UI 自动化劫持（录屏 OCR + 触控注入） · 任意文件覆写转 ART `.art` 应用映像代码执行 · 端侧零点击提权（本地 / 远程双变体）
* **活跃时间与地区**：2026 年 8 月（20th USENIX WOOT Conference on Offensive Technologies，pp. 399–411 发表；实测机型含 2025 年 11 月固件版本 OnePlus 12R 及 Samsung Galaxy S24） · 全球 Android 5 及以上生态 · 影响运行 ART 运行时的全部 Android 应用，实证利用 2 个 OnePlus 0-day 与 1 个 Samsung n-day 漏洞（OnePlus 触控注入漏洞已于固件版本 `2621_15` 修复）
* **涉事软件与样本**：概念验证非特权恶意 Android 应用；目标组件包括 OnePlus 系统服务 `IAtCmdFwd`、OnePlus 备份应用（`com.oneplus.backuprestore`，运行于 `oplus_backuprestore_app` SELinux 上下文，关联系统服务 `oplus_app_data_service` 与 `AppDataService`，应用映像路径 `/data/data/com.oneplus.backuprestore/cache/oat/arm64/BackupAndRestore.art`）、系统设置应用（`Settings.apk`），以及远程变体中的 Samsung `Quick Share Agent`；开放端口涉及本地/全接口 TCP `8940`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非特权驻留与静默获取录屏/触控闭环

* **行为序列与强迫交互**：
  1. **本地零点击链路（OnePlus 12R）**：攻击者以无特殊权限的普通 Android 应用运行在受害者设备上，滥用 `IAtCmdFwd` 系统服务缺失权限校验的 0-day 缺陷，通过 Binder IPC 向系统注入合成触控事件。
  2. 恶意应用发起屏幕录制会话，随即利用注入的触控事件自动点过系统用户同意弹窗，在无人工干预下获得屏幕捕获能力，随后转入后台服务持续执行 OCR 文本识别以实时感知当前界面状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：OCR 驱动界面操控与拉起高权备份监听端口

* **行为序列与强迫交互**：
  1. 后台服务依据录屏 OCR 返回的屏幕状态动态编排合成触控操作，自动启动预装高权备份应用（`com.oneplus.backuprestore`）并引导其进入“新设备接收”备份流程。
  2. 进入该模式后，备份应用开启热点并在 TCP `8940` 端口监听 `FileHandler` 文件传输消息。
  3. **远程 Wi-Fi 变体**：若受害者自行发起备份会话后将应用切至后台并切回常规 Wi-Fi，备份应用仍在所有网络接口保持监听 TCP `8940`，令同网段攻击者得以远程接触该攻击面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：路径遍历覆写 ART `.art` 应用映像并触发重启加载

* **行为序列与强迫交互**：
  1. 正常迁移需先完成界面 PIN 码配对，但备份应用对 TCP `8940` 端口收到的 `FileHandler` 报文未校验当前 UI 鉴权状态，且仅验证目标路径首级目录，允许经由 `../` 路径遍历实施任意文件覆写。
  2. 恶意应用（或同网段远程攻击者）向 TCP `8940` 发送构造的 `FileHandler` 消息，直接替换备份应用私有目录内可写的 ART 缓存映像文件（`BackupAndRestore.art`）。
  3. 本地场景下，恶意应用继续通过触控注入关闭并重新打开备份应用，强制 Android Runtime 加载被篡改的 `.art` 映像；远程场景则等待用户重启备份应用（或在 Samsung S24 Pwn2Own 2024 升级链中覆写 `Quick Share Agent` 的 `.art` 映像并等待其重启）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：ART 运行时劫持与跨上下文提权至 `system`

* **行为序列与强迫交互**：
  1. 备份应用重启加载伪造 `.art` 映像后，攻击者在 `oplus_backuprestore_app` 高权上下文中获得任意代码执行能力（远程变体在 Samsung S24 上可省去原 5 洞链第 5 步，直接进入 `platform_app` 上下文且重启后仍具持久性）。
  2. 在 OnePlus 12R 本地链中，攻击者借备份应用对 `oplus_app_data_service`（后端转发至运行于 `installd` 上下文的原生 `AppDataService`）的调用权限，覆写 `/data/dalvik-cache` 下系统设置应用（`Settings.apk`）的编译缓存文件，再经触控注入重启设置应用，完成向高权 `system` 用户的最终提权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **通用 ART 应用映像攻击面（App-Agnostic）**：Android 5 引入 ART 后，可执行 `.oat` 文件与 DEX 字节码受保护不可由应用自写，但用于加速冷启动的 `.art` 应用映像（缓存 C++ 镜像类与方法快照）保存在应用私有可写目录（如 `/data/data/<app>/cache/oat_primary/arm64/base.art`），成为通用提权跳板。
* **前置完整性校验绕过机制**：ART 加载映像前执行两项兼容性校验——将 `oat_checksum` 置零即可跳过 OAT 校验，而 `boot_image_checksum` 源自固件固定路径 `/system/framework/arm64/` 中的系统映像，可结合目标固件版本离线推算。
* **两类 ART 内部解析缺陷（架构摘要）**：
  * **本地解压越界写**：`ImageHeader::Block::Decompress` 未对攻击者可控的 `image_offset` 实施边界校验，结合同源 Zygote 孵化带来的已知 `lowmem` 内存布局，可在解压期越界改写已加载 `boot.art` 中高频 `ArtMethod` 的入口指针并劫持控制流。
  * **远程无 ASLR 依赖字节码注入**：利用 `ArtMethod` 重定位访问器中 `access_flags_` 判定与解释器入口替换逻辑脱节的缺陷，叠加 `ImageHeader` 未禁止区段重叠的问题（使 `ArtField` 与 `ArtMethod` 区段交叠），诱导运行时将目标方法的 `data_` 指针重定位至映像内可控字节码区域，从而在无需内存泄露的情况下于目标应用重启后持久执行任意逻辑。
* **端侧联动与缓解方向**：该研究实证“隐蔽触控注入 + 录屏 OCR 状态机”可完全自动化操控高信任系统备份组件完成漏洞触发；根本缓解路径包括取消运行期可写 `.art` 映像、对映像实施只读化或签名校验，以及补齐解压偏移边界检查与区段非重叠校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exploiting Android Apps with Counterfeit Art - USENIX WOOT '26](https://www.usenix.org/system/files/woot26-fall.pdf)
