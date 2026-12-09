# [sample] macOS 跨平台后门 SysJoker 样本分析：冒充 TypeScript 配置文件 types-config.ts 与 Google Drive 动态死信箱案（1a9a5c79）

* **攻击类型**：跨平台 APT 开发者供应链投递与隐蔽后门植入（`.ts` TypeScript 源码扩展名伪装双架构 Universal Fat Mach-O 可执行体 + Ad-Hoc 无证书签名 + 硬编码 Google Drive 下载型死信箱动态拉取 C2/载荷 + `LaunchAgents` 冒充 `com.apple.update` 持久化驻留）
* **活跃时间与地区**：历史在野持续活跃（Objective-See macOS 恶意样本库收录） · 针对软件开发供应链与项目代码仓库环境中的 macOS 终端投递 · 具体受害终端数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族**：`SysJoker`
  * **伪装载体与体量**：`SysJoker/types-config.ts`（冒充前端 TypeScript 项目配置文件） · 实测内层二进制体积 `360,176` 字节（Universal Fat Mach-O，魔数 `cafebabe00000002`，兼容 `x86_64` / `arm64` 双架构）；原始压缩归档 `SysJoker.zip` 体积 `98,977` 字节（含 3 项）
  * **签名标识**：Ad-Hoc 临时签名（`signing_id=test-555549448174817ef4cf398d975b7860466eaec7`，`adhoc=true`，无开发者证书链）
  * **持久化伪装路径**：`/Library/LaunchAgents/com.apple.update.plist`（`~/Library/LaunchAgents/com.apple.update.plist`，冒充 Apple 系统更新守护进程）
  * **死信箱 C2 入口与伪装 UA**：`hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu` · User-Agent 字符串：`macOS 10_15_7 Safari 14_1_2`
  * **主载荷 SHA-256**：`1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac`
  * **原始归档包 `SysJoker.zip` SHA-256**：`34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da`
  * **本地归档路径**：
    * 样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/SysJoker_1a9a5c797777_SysJoker.zip`
    * 样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/SysJoker_1a9a5c797777f374.ts`
    * 本地解包实体路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a9a5c797777f374\inner_extracted\1a9a5c79_types-config.ts`
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：TypeScript 配置文件扩展名伪装与供应链落地

* **行为序列与强迫交互**：
  1. 攻击者面向开发者工作环境与代码仓库/构建依赖场景，将编译后的 `360,176` 字节双架构 Universal Fat Mach-O 可执行二进制直接命名为 `types-config.ts`，利用 TypeScript 源码及配置文件扩展名制造极强的“纯文本配置脚本”伪装。
  2. 该样本不包含任何图形界面弹窗、对话框或提示按钮，完全依靠 `.ts` 文件扩展名与项目常见配置文件命名惯例诱导开发人员或构建流程误触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术（本样本静态无任何 GUI 对话框或按钮，全部欺骗性体现为文件名 `types-config.ts` 与持久化 plist 文件名 `com.apple.update.plist` 的伪装命名）。

#### 阶段 2：Ad-Hoc 临时签名执行与冒充 Apple 更新持久化驻留

* **行为序列与强迫交互**：
  1. `types-config.ts` 以 Ad-Hoc 临时签名标识 `test-555549448174817ef4cf398d975b7860466eaec7` 在本地启动，不依赖任何合法苹果开发者签名证书链。
  2. 运行后向用户目录释放并写入 `/Library/LaunchAgents/com.apple.update.plist`（`~/Library/LaunchAgents/com.apple.update.plist`），在名称上直接冒充苹果官方系统更新守护进程（`com.apple.update`），实现开机及登录态长期自动拉起驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：伪装 Safari UA 请求 Google Drive 死信箱动态取址

* **行为序列与强迫交互**：
  1. 为规避静态 C2 域名查杀与网络边界拦截，样本在二进制内部硬编码了一个合法的 Google Drive 导出下载链接 `hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu` 作为“死信箱”与动态载荷分发入口。
  2. 样本通过动态链接 `libcurl.4` 提供的 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform` 发起 HTTPS 请求，并在请求头中内嵌 `macOS 10_15_7 Safari 14_1_2` User-Agent 字符串伪装正常浏览器访问流量，从而动态获取编码后的真实 C2 地址或二阶段控制载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：本地文件系统操控与 Shell 命令执行

* **行为序列与强迫交互**：
  1. 获取远端指令或载荷后，样本调用 C++ `std::filesystem` 接口创建或删除本地目录与文件，同时借助导入的系统级原语 `_popen` 与 `_system` 直接执行 Shell 命令，完成主机环境侦察、后续载荷部署与控制执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式背离与签名特征**：
  * 扩展名伪装：文件名 `types-config.ts`（宣称 TypeScript 文件），文件头魔数实为 `cafebabe00000002`（Universal Fat Mach-O，兼容 `x86_64` 与 `arm64`），实测体积 `360,176` 字节。
  * 签名标识：`adhoc=true`，`signing_id=test-555549448174817ef4cf398d975b7860466eaec7`，无有效签名证书链。
* **Mach-O 符号表导入原语**：
  * 网络拉取（动态链接 `libcurl.4`）：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`。
  * 文件系统操作（C++ `std::filesystem`）：`__ZNSt3__14__fs10filesystem18__create_directoryERKNS1_4pathEPNS_10error_codeE`、`__ZNSt3__14__fs10filesystem8__removeERKNS1_4pathEPNS_10error_codeE`。
  * Shell 命令执行：`_popen`、`_system`。
* **内嵌高价值字符串锚点**：
  * 死信箱下载链接：`hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`。
  * 伪装持久化路径：`Library/LaunchAgents/com.apple.update.plist`、`/Library/LaunchAgents/com.apple.update.plist`。
  * 伪装浏览器 UA：`macOS 10_15_7 Safari 14_1_2`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立抓取网页链接（本档案依据 Objective-See `SysJoker.zip` 真实归档实体及内层 Mach-O 二进制静态逆向实测整理）。
* **真实下载样本**：
  * **SysJoker `types-config.ts` 原始归档与解包 Mach-O 载荷**：SHA-256 `1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac`（归档包 `SysJoker.zip` SHA-256 `34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da`） | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/SysJoker_1a9a5c797777_SysJoker.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/SysJoker_1a9a5c797777f374.ts`（解包实体路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a9a5c797777f374\inner_extracted\1a9a5c79_types-config.ts`）
