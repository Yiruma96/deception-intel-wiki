# [sample] macOS_202610_LummaStealer_FatMachO_811KB_ZeroPlaintextCpp_e58caff4（macOS LummaStealer 跨平台 C++ Fat Mach-O 零明文加密窃密样本）

* **攻击类型**：跨平台信息窃密木马（Cross-Platform Infostealer） · `macOS` Universal Fat Mach-O 静默文件收割载荷（编译期全量字符串加密、无 UI 交互）
* **活跃时间与地区**：2026-10-31 首次捕获（MalwareBazaar 实时样本池入库） · 活跃地区、实际感染量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **伪装载体**：独立裸二进制载荷（原始样本名 `e58caff40b3056f1.bin`，静态不含 `.dmg`/`.pkg` 外壳或独立应用包资源）
  * **恶意家族**：`LummaStealer-macOS-MachO`（情报归档同时关联 `AMOS` 标签）
  * **载荷结构与签名**：811,040 字节 Universal Fat Mach-O（魔数 `0xcafebabe`，含 `x86_64` 与 `arm64` 双架构切片）；无 Apple 开发者签名证书与 `Entitlements`
  * **SHA-256 哈希**：
    * 解包 Mach-O 实样：`e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a`
    * 原始归档 ZIP：`e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a`（注：原归档记录与载荷同哈希索引，以本地样本总库落盘文件为准）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LummaStealer-macOS-MachO_e58caff40b30_e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LummaStealer-macOS-MachO_e58caff40b3056f1.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部社会工程投递与裸 Mach-O 载荷落地

* **行为序列与强迫交互**：
  1. 本地落盘样本为 811,040 字节独立 Fat Mach-O 可执行文件，未携带 `.dmg` 镜像、`.pkg` 安装包或网页前端代码。
  2. 根据原样本档案对 `LummaStealer` / `AMOS` 家族的投递上下文记录，此类载荷通常在外部阶段经由仿冒软件下载页（`.dmg` 安装包）或终端命令诱骗（ClickFix 粘贴执行）投递至受害者 Mac 并触发运行。
* **真实诱骗原话 / 界面文案**：原文未披露本独立载荷对应的具体外围投递话术（静态二进制内不含任何投递页文案）。

#### 阶段 2：双架构兼容与编译期零明文加密规避

* **行为序列与强迫交互**：
  1. 载荷采用 `0xcafebabe` 通用胖二进制封装，同时内嵌 `x86_64` 与 `arm64` 两条原生指令切片，无需依赖 Rosetta 2 转译即可覆盖 Intel 与 Apple Silicon 全系列 Mac。
  2. 全文件实施编译期字符串加密，可打印字符占比极低（`printable_ratio = 0.001`，仅 671 条低信息量字符串），二进制中不存在明文 URL、浏览器路径、加密钱包扩展名或 `osascript` 脚本字符串。
  3. 符号表与元数据不含任何 Objective-C 类、AppKit 或 WebKit 接口，执行过程中载荷本身不创建图形窗口或系统授权弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台无界面二进制，不展示窗口或密码框交互）。

#### 阶段 3：文件系统递归遍历与临时目录暂存清理

* **行为序列与强迫交互**：
  1. 静态导入表实证显示，载荷密集调用 C++ 标准库 `libc++` 的 `std::__fs::filesystem` 文件系统原语，包括 `recursive_directory_iterator` 与 `directory_iterator`。
  2. 通过 `__temp_directory_path` 与 `__create_directories` / `__create_directory` 在系统临时目录建立暂存路径，借助 `__file_size`、`__status` 与 `__copy_file` 将目标文件复制归拢。
  3. 在完成暂存与打包前置处理后，调用 `__remove` 与 `__remove_all` 清理临时文件痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：运行期凭据解密与数据外传（家族上下文边界）

* **行为序列与强迫交互**：
  1. 结合原样本档案所引 `LummaStealer` / `AMOS` 同家族动态行为模式，程序在运行期逐项解密内存中的目标路径（钥匙串、浏览器凭据、加密钱包数据）与 C2 地址后执行打包外传。
  2. 注：由于该二进制实施了全量编译期字符串加密，上述具体窃密清单、是否动态拉起密码弹窗及 C2 外传协议在本静态实样中均不可直接观测，仅作家族行为边界标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 双切片结构实证（实样 `811,040` 字节）**：
  * 头部魔数 `0xcafebabe`（`nfat = 2`），除最底层标准系统动态库外无其他第三方框架与 GUI 依赖：
    ```text
    Slice 0: x86_64 (cputype=0x1000007, filetype=2 MH_EXECUTE, ncmds=18, sym_count=149, size=384,784 B)
    Slice 1: arm64  (cputype=0x100000c, filetype=2 MH_EXECUTE, ncmds=19, size=401,440 B)

    Linked Dylibs:
      /usr/lib/dyld
      /usr/lib/libc++.1.dylib
      /usr/lib/libSystem.B.dylib
    ```
* **`std::__fs::filesystem` 文件收割导入符号链**：
  * 从二进制符号表中直接提取出完整的文件枚举、属性检测、临时目录复制与清理符号集合：
    ```text
    __ZNSt3__14__fs10filesystem28recursive_directory_iteratorC1ERKNS1_4pathENS1_17directory_optionsEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem18directory_iteratorC1ERKNS1_4pathEPNS_10error_codeENS1_17directory_optionsE
    __ZNSt3__14__fs10filesystem21__temp_directory_pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem20__create_directoriesERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem18__create_directoryERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem8__removeERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem11__file_sizeERKNS1_4pathEPNS_10error_codeE
    __ZNSt3__14__fs10filesystem8__statusERKNS1_4pathEPNS_10error_codeE
    ```
* **零明文字符串对抗与静态观测边界**：
  * `objc_classes`、`objc_methods`、`frameworks`、`urls` 与界面/密码框提示字符串均为空；全文件采用编译期字符串加密隐藏网络配置与目标路径，静态层仅可直证双架构原生封装与文件枚举/复制/删除链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案依据原样本分析档案及本地落盘 Mach-O 实样静态核验整理）。
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（原始文件名：`e58caff40b3056f1.bin`，归档家族标签：`AMOS` / `LummaStealer-macOS-MachO`）
  * 完整 SHA-256：`e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LummaStealer-macOS-MachO_e58caff40b30_e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LummaStealer-macOS-MachO_e58caff40b3056f1.macho`
