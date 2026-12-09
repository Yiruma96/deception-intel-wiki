# [APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门

* **攻击类型**：跨平台 APT 后门植入与合法云服务死信箱隐蔽 C2 通信（源码扩展名伪装可执行 Mach-O + Google Drive 动态载荷/C2 通道 + LaunchAgents/LaunchDaemons 冒充系统组件持久化；并关联同滥用 Google Drive API 充当 C2 的 Storm Cloud `Gimmick` 后门实样）
* **活跃时间与地区**：历史在野持续活跃（SysJoker 覆盖 Windows/Linux/macOS 三端，Objective-See 收录 macOS 实样；同架构云盘 C2 家族 Gimmick 由 Volexity 归因于 Storm Cloud APT） · 针对开发者供应链与办公/企业 macOS 终端 · 具体受害数量与涉案金额原始档案未披露
* **涉事软件与样本**：
  * **SysJoker macOS 后门样本**：`SysJoker/types-config.ts`（双架构 Universal Fat Mach-O，魔数 `cafebabe00000002`，实测体积 `360,176` 字节，Ad-Hoc 临时签名 `signing_id=test-555549448174817ef4cf398d975b7860466eaec7`；SHA-256：`1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac`）；原始归档 `SysJoker.zip`（SHA-256：`34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da`）；硬编码 Google Drive 死信箱下载链接：`hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`；伪装持久化路径：`~/Library/LaunchAgents/com.apple.update.plist`；伪装 User-Agent：`macOS 10_15_7 Safari 14_1_2`
  * **同构云盘 C2 关联实样——Storm Cloud `Gimmick` macOS 后门**：`Gimmick/CorelDRAW`（双架构 Universal Fat Mach-O，魔数 `cafebabe00000002`，实测体积 `730,896` 字节，Ad-Hoc 临时签名 `signing_id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`；SHA-256：`2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f`）；原始归档 `Gimmick.zip`（SHA-256：`858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f`）；伪装持久化文件：`Library/LaunchDaemons/com.CorelDRAW.va.plist`、`Library/LaunchAgents/com.CorelDRAW.va.plist`；滥用云端 API：`hxxps://www[.]googleapis[.]com/drive/v3/files`、`hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart`、`hxxps://www[.]googleapis[.]com/drive/v2/files/trash`；外网 IP 探测接口：`hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文件扩展名与办公软件伪装投递

* **行为序列与强迫交互**：
  1. **SysJoker 开发者配置文件伪装**：攻击者针对软件开发团队及项目构建环境，将编译后的双架构 Universal Fat Mach-O 可执行文件（同时兼容 x86-64 与 Apple Silicon）直接命名为 `types-config.ts`，借助前端 TypeScript 配置文件扩展名混入开发包、npm 依赖或代码仓库目录中，诱导开发人员误判为普通源码配置或脚本而触发执行。
  2. **Gimmick 办公图形工具伪装**：Storm Cloud APT 组织的 `Gimmick` 后门则将 `730,896` 字节 Universal Fat Mach-O 命名为 `CorelDRAW`，冒充常见商业办公图形设计软件本体投递给目标用户，降低用户对可执行程序的戒心。
  3. 两者均不含任何面向用户的引导弹窗或授权提示界面，完全依靠文件命名、扩展名伪装及即开即用假象完成静默入口突破。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术（两类样本静态均无对话框 UI，欺骗性体现为伪装文件名 `types-config.ts` 与 `CorelDRAW`）。

#### 阶段 2：无证书 Ad-Hoc 签名落地与系统组件名持久化

* **行为序列与强迫交互**：
  1. **SysJoker 冒充 Apple 更新自启**：`types-config.ts` 仅携带 Ad-Hoc 临时签名（`signing_id=test-555549448174817ef4cf398d975b7860466eaec7`，无有效开发者证书链），运行后在用户目录释放并写入 `/Library/LaunchAgents/com.apple.update.plist`（`~/Library/LaunchAgents/com.apple.update.plist`），冒充苹果官方系统更新守护进程实现开机/登录持久化驻留。
  2. **Gimmick 冒充 CorelDRAW 驻留**：`CorelDRAW` 同样仅使用 Ad-Hoc 临时签名（`signing_id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`），通过执行 `launchctl load/unload -w` 向 `Library/LaunchDaemons/com.CorelDRAW.va.plist` 与 `Library/LaunchAgents/com.CorelDRAW.va.plist` 写入持久化启动项，以正版应用关联组件名义长期潜伏并规避人工排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：滥用合法 Google Drive 死信箱与 API 获取控制指令

* **行为序列与强迫交互**：
  1. **SysJoker Google Drive 死信箱动态寻址**：`types-config.ts` 借助 `libcurl.4`（`_curl_easy_init`/`_curl_easy_setopt`/`_curl_easy_perform`）并伪装 `macOS 10_15_7 Safari 14_1_2` User-Agent，直接请求硬编码的 Google Drive 导出下载链接 `hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`，从而绕过传统基于恶意 C2 域名的边界封堵，动态拉取编码后的真实 C2 地址或下一阶段载荷。
  2. **Gimmick 全量寄生 Google Drive v2/v3 API**：`CorelDRAW` 不自建独立 C2 域名，先调用 `curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php --connect-timeout 10 -m 20` 获取受控终端的公网 IP 作为主机指纹；随后利用内置访问令牌（`_drive_accessToken`）与 AES-128 解密逻辑（`AES128DecryptWithKey:decryptData:`）全量调用合法 `googleapis.com` 接口列举、下载、上传指令文件，并通过 `httpDownFile:resultBlock:` 将下发指令落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：本地命令执行、文件外传与云端痕迹清理

* **行为序列与强迫交互**：
  1. **SysJoker 文件系统操作与 Shell 执行**：样本通过 C++ `std::filesystem` 接口创建或删除本地目录及临时文件，并调用 `_popen` / `_system` 执行系统 Shell 命令以完成后续侦察与载荷部署。
  2. **Gimmick 定时窃密回传与回收站清痕**：`CorelDRAW` 链接 `/System/Library/Frameworks/Security.framework` 具备系统钥匙串访问能力，同时通过 `_system`、`_popen`、`_sysctl`、`_sysctlbyname` 执行系统命令与主机信息采集；后台利用 `startTimerUploadDrive`、`checkDriveFailUploadTask` 与 `uploadFileWithCreds:item:succed:fail:` 定时将窃取文件通过 `multipart` 接口上传至 Google Drive，并在任务完成后调用 `hxxps://www[.]googleapis[.]com/drive/v2/files/trash` 接口清理云端回收站痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **SysJoker `types-config.ts` 实测静态锚点（`1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac`）**：
  * **格式背离**：扩展名为 `.ts`（TypeScript 源码），文件头魔数实为 `cafebabe00000002`（Universal Fat Mach-O），实测体积 `360,176` 字节，`adhoc=true`，`signing_id=test-555549448174817ef4cf398d975b7860466eaec7`，无证书链。
  * **符号表与依赖原语**：
    * 网络拉取（`libcurl.4`）：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`
    * 文件系统操作（`std::filesystem`）：`__ZNSt3__14__fs10filesystem18__create_directoryERKNS1_4pathEPNS_10error_codeE`、`__ZNSt3__14__fs10filesystem8__removeERKNS1_4pathEPNS_10error_codeE`
    * 命令执行：`_popen`、`_system`
  * **硬编码死信箱与持久化字符串**：`hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`、`Library/LaunchAgents/com.apple.update.plist`、`/Library/LaunchAgents/com.apple.update.plist`、`macOS 10_15_7 Safari 14_1_2` UA。
* **Storm Cloud `Gimmick` (`CorelDRAW`) 实测静态锚点（`2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f`）**：
  * **二进制与签名**：`730,896` 字节 Universal Fat Mach-O（魔数 `cafebabe00000002`），Ad-Hoc `signing_id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`，无有效签名证书链，链接 `/System/Library/Frameworks/Security.framework`。
  * **Objective-C 核心方法与导入符号**：
    * 导入 C 符号：`_system`、`_popen`、`_sysctl`、`_sysctlbyname`
    * ObjC 方法：`AES128DecryptWithKey:decryptData:`、`JSONObjectWithData:options:error:`、`uploadFileWithCreds:item:succed:fail:`、`checkDriveFailUploadTask`、`startTimerUploadDrive`、`_drive_accessToken`、`httpDownFile:resultBlock:`
  * **持久化与云端 C2 端点字符串**：
    * 持久化：`Library/LaunchDaemons/com.CorelDRAW.va.plist`、`Library/LaunchAgents/com.CorelDRAW.va.plist`、`launchctl load/unload -w %s`
    * 云盘 API 与 IP 探测：`hxxps://www[.]googleapis[.]com/drive/v3/files`、`hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart`、`hxxps://www[.]googleapis[.]com/drive/v2/files/trash`、`curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php --connect-timeout 10 -m 20`

---

### 来源清单（权威网页 + 真实样本归档）

* **真实下载样本**：
  * **SysJoker macOS 后门（`types-config.ts` Universal Fat Mach-O）**：SHA-256：`1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/SysJoker_1a9a5c797777_SysJoker.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/SysJoker_1a9a5c797777f374.ts`
  * **Storm Cloud `Gimmick` macOS 后门（`CorelDRAW` Universal Fat Mach-O）**：SHA-256：`2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Gimmick-StormCloud_2a9296ac999e_Gimmick.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Gimmick-StormCloud_2a9296ac999e78f6.bin`
