# [事件] BianLian与BadPack畸形包头APK诱装弹出银行登录覆盖层窃密

* **攻击类型**：高危权限诱导与打包器对抗 · BadPack 畸形 ZIP 包头绕过静态扫描及 Android APK 解析器差异拒绝服务（GhostMap）
* **活跃时间与地区**：2024 年（Unit 42 统计全年约 9,200 个 BadPack 样本）至 2026 年 8–11 月（Bitdefender 披露 GhostMap） · 全球 · 影响 Android 10 及以上版本（已在运行 Android 17、2026-08-05 安全补丁的 Google Pixel 10 复现）；Anatsa、Cerberus、BianLian 等银行木马采用同类 BadPack 封装
* **涉事软件与样本**：伪装及载体为采用 BadPack 畸形 ZIP 打包器封装的野外银行木马释放器（banking dropper）与概念验证 APK（测试示例 APK 体积 8,408 字节，无可执行代码且不申请任何权限）；恶意家族涉及 Anatsa、Cerberus、BianLian；Bitdefender 检出定名为 `Android.Riskware.Ghostmap.rA`；源码未披露具体 SHA-256 哈希、包名或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：封装投放与绕过静态扫描

* **行为序列与强迫交互**：
  1. 银行木马团伙（包括 Anatsa、Cerberus 与 BianLian）在生成 APK 释放器时使用 BadPack 类打包器，刻意破坏 ZIP 条目头信息，使常规安全分析工具与杀毒引擎在解包静态查杀时报错失败，而终端手机仍可正常解析安装。
  2. 2026 年 8 月 12 日，Bitdefender Labs 捕获到一个在野外传播的此类畸形打包银行木马释放器样本；该样本在尝试安装时直接触发分析模拟器崩溃，其内部恶意载荷尚未运行即终止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端侧安装解析与原生层越界读触发（GhostMap 机制）

* **行为序列与强迫交互**：
  1. 受害设备尝试安装或扫描畸形 APK 时，Android 安装器或安全应用调用系统原生库读取条目；由于清单文件（manifest）等被置于异常条目中，系统在安装阶段即因跨过真实文件末尾读取未映射内存而发生 `SIGBUS` 崩溃，导致应用无法正常落地或扫描进程直接闪退。
  2. 研究人员进一步验证：若仅对应用安装后由系统核心服务自动解析的小型资源文件施加同类畸形编码，APK 可顺利通过安装并静默驻留，无需用户打开应用或授予任何权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统服务重启死循环、卸载阻断与安全检测致盲（理论扩展利用面）

* **行为序列与强迫交互**：
  1. **设备持久化瘫痪**：`system_server` 在系统启动及安全模式初始化期间遍历已安装应用并解析该畸形资源，约 1 秒后即发生 `SIGBUS` 崩溃并由 `Zygote` 重启；实测在常规启动中循环崩溃 110 次、在安全模式下同样触发 72 次崩溃循环，仅能通过恢复出厂设置（擦除用户本地数据）或提前开启 USB 调试下的早期 ADB 脚本竞态删除恢复（据报告评估，此类后果存在被用于勒索施压的风险，但尚未在野外观测到实际利用）。
  2. **恶意应用防卸载**：若恶意应用仅畸形化自身应用图标资源，桌面启动器、系统「设置」应用列表及应用详情页在绘制图标时均会触发崩溃，导致用户无法通过常规系统界面卸载已在后台运行的恶意软件。
  3. **致盲端侧安全工具**：任何第三方安全应用或沙箱调用 `PackageManager.getPackageArchiveInfo()` 解析该文件时，进程会在原生层直接死亡（无法被 Java `catch (Throwable)` 捕获），从而规避扫描标记。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **BadPack 与解析器差异（Parser Differential）核心成因**：
  * `system/libziparchive/zip_archive.cc` 仅当 `data->method == kCompressStored` 时校验 `data->uncompressed_length > cd_offset - data_offset`，对其余 16 位压缩方法字段值跳过长度边界检查。
  * `frameworks/base/libs/androidfw/AssetsProvider.cpp` 仅检查条目是否为 `kCompressDeflated`，对其余所有方法值一律按未压缩路径处理，直接依据未经校验的 `entry.uncompressed_length` 向内核请求 `mmap` 文件映射（对比安全实现 `ZipFileRO` 仅对 stored 使用未压缩长度、其余使用压缩长度）。
* **两条原生 `SIGBUS`（`signal 7, code 2 BUS_ADRERR`）触发路径**：
  1. **流式读取路径**：`AssetManager$AssetInputStream.read` -> `android::NativeAssetReadChar` (`libandroid_runtime.so`) -> `android::_FileAsset::read` (`libandroidfw.so`) -> `__memcpy_aarch64_simd` (`libc.so`)。实测 8,408 字节 APK 被映射为约 16,781,312 字节（~16 MB），读取至超出文件实际末尾约 197,000 字节处触发硬件页错误。
  2. **整块对齐拷贝路径（XML/图标加载）**：`PackageManager.getPackageArchiveInfo` -> `ApkLiteParseUtils.parseApkLiteInner` -> `ApkAssets.openXml` -> `android::NativeOpenXml` -> `android::_FileAsset::getIncFsBuffer(bool)`（内联 `Asset.cpp` 中 `_FileAsset::ensureAlignment` 依据声明长度分配并拷贝缓冲区），直接引发不可捕获的原生进程终止。
* **历史同类缺陷与披露状态**：文中对比了 Master Key（2013，`CVE-2013-4787`）、Janus（2017，`CVE-2017-13156`）及 `CVE-2016-6724`；Bitdefender 于 2026 年 8 月 20 日与 25 日两次提交 Google 漏洞奖励计划，截至报告发布（2026-11-05）Google 认为不在安全补丁修复范围内，已转交功能团队在后续大版本中评估。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender Labs: GhostMap & BadPack Android Malware](https://www.bitdefender.com/en-gb/blog/labs/ghostmap-android)
