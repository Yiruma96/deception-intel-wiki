# [sample] WaveShaper（92ff0877）冒充苹果系统守护进程 com.apple.act.mond 的 macOS 目录遍历与 osascript 窃密样本剖析

* **攻击类型**：高危权限诱导 · macOS 苹果系统守护进程命名伪装（`com.apple.act.mond`）与 `osascript` 自动化窃密后门
* **活跃时间与地区**：2026 年 DefSecSentinel 曝光，收录于 Objective-See 在野恶意样本归档（本机分析日期 2026-12-07）· 地区分布与具体感染规模未在单包档案中披露
* **涉事软件与样本**：伪装苹果守护进程可执行文件名 `com.apple.act.mond`；恶意家族 `WaveShaper`；原始归档 `WaveShaper.zip`（SHA-256 `1b5c389b90a554eace3b1e65f5b775933ccaa00dc4c517ff534046f92eebdc09`）；主载荷 `WaveShaper/com.apple.act.mond`（Mach-O Universal Fat `cafebabe00000002`，其中 `x86_64` 切片 `ncmds=19`、`sym_count=2765`，全文件 `657,424` 字节；旧档案曾标注 `Ad-Hoc` 签名标识 `macWebT-55554944c848257813983360905d7ad0f7e5e3f5`，本地实测证书链为空；SHA-256 `92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/WaveShaper_92ff08773995_WaveShaper.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/WaveShaper_92ff08773995ebc8.mond`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Apple 系统守护进程命名空间落盘

* **行为序列与强迫交互**：
  1. 攻击者将 `657,424` 字节的 C++ 恶意二进制直接命名为 **`com.apple.act.mond`**，刻意模仿 macOS 官方 `com.apple.*` 后台活动监控守护进程命名空间。
  2. 样本落盘后不展示桌面图标或常规业务主界面，以守护进程形态潜伏运行，企图混入系统组件清单并降低用户及基础排查工具的警觉性。
* **真实诱骗原话 / 界面文案**：原文及静态实样未披露投递落地页及前端安装诱导话术。

#### 阶段 2：调用 osascript 与系统命名空间掩护触发授权/自动化操作

* **行为序列与强迫交互**：
  1. 静态逆向在二进制内检出明文路径 `/usr/bin/osascript` 及 Apple PropertyList DTD 头字符串（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`），表明样本具备调用 AppleScript 自动化与解析/生成 `.plist` 属性列表的能力。
  2. 当进程以 `com.apple.act.mond` 身份触发系统授权或辅助功能/自动化交互时，高仿的 `com.apple.*` 标识易使受害者误认为属于苹果官方系统组件变更请求而点击放行。
  3. 静态分析边界说明：本样本已提取的静态字符串中未包含硬编码的 `osascript` / `NSAlert` 弹窗逐字文本，实际弹窗话术与交互提示依赖运行期下发或未在静态节选中展开的逻辑。
* **真实诱骗原话 / 界面文案**：原文及静态实样未披露具体的弹窗或提示逐字文案。

![阶段 2 实景（机制参照）：macOS 同类冒充 com.apple.* 守护进程弹出系统授权密码框界面参照（图中以 com.apple.audio.driver2 为例展示「wants to make changes. Enter your password to allow this.」弹窗）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（机制参照）：macOS 系统设置「Security & Privacy → Privacy → Accessibility」中已勾选 com.apple.* 伪装进程的控制权界面参照](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：C++17 递归枚举文件系统与元数据采集

* **行为序列与强迫交互**：
  1. 载荷通过 C++17 标准库 `std::__fs::filesystem::directory_iterator` 递归遍历目标目录。
  2. 在遍历过程中调用 `__Z10getCreatedRKNSt3__14__fs10filesystem4pathE`、`__Z11getModifiedRKNSt3__14__fs10filesystem4pathE` 与 `directory_entry::__get_size` 等方法，批量采集目标文件名、文件大小及创建时间（ctime）、修改时间（mtime）等元数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借助 libcurl 信道实施数据外传

* **行为序列与强迫交互**：
  1. 样本静态导入 `libcurl.4` 网络框架，具备独立的 HTTP/HTTPS 外联通信能力，可将采集到的目录与文件数据外传至攻击者服务器。
  2. 静态分析边界说明：当前已核验的静态节选字符串中未见明文回传 C2 URL 或具体窃密路径清单，目标外传地址需在完整动态运行或服务端下发阶段进一步确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与签名特征**：
  * 主载荷 `WaveShaper/com.apple.act.mond` 体积 `657,424` 字节，文件头为 `cafebabe00000002`（双架构 Mach-O Universal Fat），其中 `x86_64` 切片含 `19` 个加载命令（`ncmds=19`）与 `2,765` 个符号（`sym_count=2765`）。
  * 本地证书链检测为空（`bin_certs=[]`），无法印证外部情报或旧档案记录的 `macWebT-55554944c848257813983360905d7ad0f7e5e3f5` Ad-Hoc 标识。
* **关键导入符号与行为字符串**：
  * **自动化与属性列表字符串**：
    ```text
    /usr/bin/osascript
    hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd
    ```
  * **C++17 文件系统遍历与元数据采集符号**：
    ```text
    __Z10getCreatedRKNSt3__14__fs10filesystem4pathE
    __Z11getModifiedRKNSt3__14__fs10filesystem4pathE
    __ZNKSt3__14__fs10filesystem18directory_iterator13__dereferenceEv
    __ZNKSt3__14__fs10filesystem15directory_entry10__get_sizeB8ne200100EPNS_10error_codeE
    ```
  * **网络外联能力**：导入 `libcurl.4` 动态库。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 2026 年 DefSecSentinel 曝光与 Objective-See 归档之本地样本逆向分析；关联主事件档案为 `Phexia` 与新一代 macOS 窃密木马重置 TCC 历史逼迫重弹授权窗案）
* **真实下载样本**：
  * `com.apple.act.mond` 主载荷（SHA-256：`92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a`）：[WaveShaper_92ff08773995ebc8.mond](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/WaveShaper_92ff08773995ebc8.mond) / [com.apple.act.mond](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92ff08773995ebc8/com.apple.act.mond)
  * `WaveShaper.zip` 归档包（SHA-256：`1b5c389b90a554eace3b1e65f5b775933ccaa00dc4c517ff534046f92eebdc09`）：[WaveShaper_92ff08773995_WaveShaper.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/WaveShaper_92ff08773995_WaveShaper.zip) / [WaveShaper.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WaveShaper.zip)
