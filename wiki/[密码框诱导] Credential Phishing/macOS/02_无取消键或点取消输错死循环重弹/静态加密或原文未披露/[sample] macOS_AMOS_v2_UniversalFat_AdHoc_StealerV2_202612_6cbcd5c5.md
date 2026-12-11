# [sample] macOS_AMOS_v2_UniversalFat_AdHoc_StealerV2_202612_6cbcd5c5（2026年12月 AMOS v2 双架构 C++ 字符串加密及 Ad-Hoc 签名窃密实样）

* **攻击类型**：密码框诱导 · Universal Fat C++ 字符串全加密窃密二进制 + Ad-Hoc 签名与特权 Entitlements 模板 + 伪双按钮系统授权弹窗递进重弹
* **活跃时间与地区**：首次捕获日期 2026-12-02 · 地区未披露 · 单包实测体积 `723,072` 字节（706 KB），覆盖 `x86_64 + arm64` 双架构
* **涉事软件与样本**：原始交付文件名 `amos_d1dxajouzpz3eomc.macho`；恶意家族 `AMOS (v2)` / `AMOS (AtomicStealer)`；签名与工程标识：无 Apple 商业证书，情报记录 CodeDirectory Ad-Hoc 编译标识符为 `macos-stealer-v2-55554944`（`-55554944` 为 Xcode/ld64 自动 ad-hoc 后缀），内嵌权限声明包括 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.security.temporary-exception.mach-lookup.global-name`；样本 SHA-256：`6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_(v2)_6cbcd5c5b3c1_6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_(v2)_6cbcd5c5b3c1bdef.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无公证双架构 C++ 载荷投递与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 2026-12-02 捕获的 `amos_d1dxajouzpz3eomc.macho`（723,072 字节 `Universal Fat` 单文件二进制）通过终端粘贴投递或无签名压缩包/磁盘映像落地用户主机。
  2. 载荷仅使用 Ad-Hoc 签名且缺乏任何 Apple 商业签名证书，在系统 Gatekeeper 拦截提示下诱导受害者执行“右键打开”或“仍要打开”放行运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投递页面具体话术。

#### 阶段 2：运行期解密并弹出保留「取消 / 好」伪双按钮的高仿系统授权框（同家族动态行为）

* **行为序列与强迫交互**：
  1. 样本对核心弹窗脚本与 C2 配置实施高强度静态加密（明文区仅保留 C++ STL 符号与 Entitlements 模板，静态提取不到明文弹窗 URL 或文本）。
  2. 按照 `AMOS v2` 同家族动态执行链，载荷启动后在内存中解密指令并初次弹出高仿 macOS `SecurityAgent` 风格的系统授权弹窗：界面刻意保留 `Cancel`（取消）与 `OK`（好）双按钮以降低用户戒心，但点击取消会被循环拦截并重弹，使取消操作失效。
* **真实诱骗原话 / 界面文案**：

> **【同序列伪双按钮高仿系统授权弹窗参考文案（本样本静态串表加密不可见）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。）

![阶段 2 实景（本机实拍 · 同序列真实界面参照）：高仿 macOS 系统授权弹窗，锁图标旁写 "com.apple.audio.driver2 wants to make changes." 及 "Enter your password to allow this."，用户名栏预填 "user"，底部保留 "Cancel" 与 "OK" 双按钮](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：留空或输错密码触发递进报错重输提示框（同家族动态行为）

* **行为序列与强迫交互**：
  1. 当受害者留空密码框或输入虚假口令提交时，载荷经本地凭据校验判定失败，弹窗立即切换为 `System Preferences` 风格的递进报错态。
  2. 弹窗提示密码错误并附带剩余重试次数计数，迫使用户交出真实 macOS 开机口令。
* **真实诱骗原话 / 界面文案**：

> **【同序列递进报错重输提示框参考文案】**
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。（4/10））

![阶段 3 实景（本机实拍 · 同序列递进报错界面参照）：macOS System Preferences 风格窗口，灰色标题栏下为橙色挂锁图标与 "Incorrect password. Please try again. (4/10)" 提示，下方设蓝色边框密码框与蓝色 "Continue" 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：全盘文件递归遍历收集、复制打包与痕迹清理

* **行为序列与强迫交互**：
  1. 载荷通过 C++20/libc++ `std::filesystem::recursive_directory_iterator` 递归遍历用户目录，筛选收集文档、浏览器数据、钥匙串与钱包文件。
  2. 调用 `__copy_file` 与 `ofstream`/`ifstream` 完成数据读写与打包暂存，在回传 C2 后调用 `__remove_all` 清理临时目录痕迹（C2 地址因字符串加密静态不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制架构与字符串加密**：实测 `723,072` 字节，魔数 `0xcafebabe`（Universal Fat 双架构，覆盖 `x86_64` 与 `arm64`），`sym_count=267`，`objc_classes` 为空；明文可读率仅 `0.001`，核心脚本与 C2 字符串表经静态加密保护。
* **Ad-Hoc 签名与权限声明（Entitlements）**：
  * 情报记录编译期 Ad-Hoc 标识：`macos-stealer-v2-55554944`（部分截断静态扫描未直接检出该标识串，仅读出明文 Entitlements plist）。
  * 987 条明文字符串中检出的特权配置项：
    * `com.apple.security.get-task-allow`
    * `com.apple.security.temporary-exception.files.absolute-path.read-only`
    * `com.apple.security.temporary-exception.mach-lookup.global-name`
* **`LC_SYMTAB` 核心文件遍历与打包符号**：
  * C++ STL 基础符号：`__ZNSt3__13map...`
  * 递归遍历深度符号：`__ZNKSt3__14__fs10filesystem28recursive_directory_iterator5depthEv`
  * 文件批量复制与删除符号：`__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE`、`__remove_all`
  * 文件读写流符号：`__ZNSt3__114basic_ofstream...`、`basic_ifstream...`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_(v2)_6cbcd5c5b3c1_6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_(v2)_6cbcd5c5b3c1bdef.macho`
