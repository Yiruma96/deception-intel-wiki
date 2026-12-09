# [sample] macOS MacSync 162KB 无签名紧凑型 DMG 模板实样（47a5467c）

* **攻击类型**：密码框诱导 · 无签名紧凑型 DMG 侧载投递与前置假系统密码框窃密
* **活跃时间与地区**：2026 年 4 月 15 日首次捕获（来源：MalwareBazaar）· 活跃地区未披露
* **涉事软件与样本**：恶意家族 `MacSync` · 解包内层伪装应用 `AppleLake`（`CFBundleIdentifier`：`com.utils.AppleLake`，`CFBundleExecutable`：`AppleLake`，`LSMinimumSystemVersion`：`10.15`，`LSUIElement`：`false`）· ad-hoc 签名（`signing_id=com.utils.AppleLake`，无正式 Apple Developer ID 证书与权限声明）· 载荷文件 `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg`（`165,927` 字节，解包释放 `1,386,496` 字节，含 3 个 Mach-O 二进制）· SHA-256 `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82` · 样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_47a5467c35b3_47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_47a5467c35b34a28.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：紧凑型无签名 DMG 投递与挂载触发

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒工具官网或搜索广告投递体积仅 `165,927` 字节（约 162 KB）的标准化 DMG 磁盘映像（与同家族 2026 年多个季度捕获的小体积 DMG 投放模板特征一致）。
  2. 受害者下载并双击挂载该 DMG 映像，镜像内置定制背景图（`has_bg_image=true`），展示 `AppleLake` 应用图标（贴近苹果体系命名以降低戒心）。
  3. 由于应用包仅采用 ad-hoc 签名而无正式开发者证书，流程依赖受害者手动确认 Gatekeeper 信任提示并运行该未公证应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动前置假系统密码框索密

* **行为序列与强迫交互**：
  1. 依据 `MacSync` 同族动态行为参考，应用启动后在呈现任何正常软件主界面之前，先行弹出自绘或模态仿 macOS 系统密码框。
  2. 诱骗界面借系统更新、安装初始化或安全组件授权名义，迫使受害者输入 macOS 登录开机密码（静态层面因载荷经多层编码封装，未直接暴露明文弹窗文本）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 静态字节未直接解出逐字弹窗文案；同族参考动态行为以「系统更新/工具需要授权，请输入密码」样式仿冒 macOS 系统认证框索取开机密码。
>
> **【同行为序列参考界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列真实界面参照）：灰色系统模态弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为 Password 输入框与单一 OK 按钮。](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：静默窃密与假损坏警告退场掩护

* **行为序列与强迫交互**：
  1. 依据 `MacSync` 同族动态行为参考，内层载荷经多层 `base64` 与 `gzip` 动态释放后调用 `_system` 执行命令，完成密码与本地凭据采集并外传。
  2. 凭据收割完成后，前台主动弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错尾窗，诱导受害者主动点击推出 DMG 镜像，掩盖后台已完成静默窃密的事实（本样本静态分析未见明文 C2 域名）。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列参考界面文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“‘TinkaOTP’已损坏，无法打开。您应该推出磁盘映像。”）
> * `"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（“此项目位于磁盘映像‘TinkaOTP.dmg’上。Chrome 今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。”）

![阶段 3 实景（同序列退场掩护弹窗参照）：深色系统警告弹窗，黄色感叹号三角图标，提示 “TinkaOTP” is damaged and can’t be opened. You should eject the disk image.，下方含 Eject Disk Image 与 Cancel 按钮。](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 与包结构实测**：
  * 磁盘实测 DMG 体积 `165,927` 字节，解包释放 `1,386,496` 字节内容；含定制背景图，无安装脚本（`scripts=[]`）与明文镜像字符串（`dmg_strings=[]`）。
  * `Info.plist` 元数据：
    ```text
    CFBundleIdentifier = com.utils.AppleLake
    CFBundleName = AppleLake
    CFBundleExecutable = AppleLake
    LSMinimumSystemVersion = 10.15
    LSUIElement = false
    ```
  * 注：早期研判曾提及 `www.app` 占位结构，经本地字节解包核验，实际可执行应用包为 `AppleLake`（`com.utils.AppleLake`）。
* **Mach-O 符号与对抗边界**：
  * 内含 3 个 Mach-O 架构切片（`x86_64` × 2 + `arm64`），签名信息为 `signing_id=com.utils.AppleLake`、`adhoc=true`、`signed=true`，`entitlements` 与 `certs` 均为空。
  * 静态导入符号仅可见 `_system`（符号总数 14–15），未见明文 URL 或高价值行为字符串，真实逻辑由多层编码动态释放，导致静态层面无法直接读取诱骗弹窗原文与外传 C2。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本地单包实测独立剖析档案（关联专题：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`，无外部独立网页报告 URL）
* **真实下载样本**：
  * MalwareBazaar 本地归档样本，完整 SHA-256：`47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_47a5467c35b3_47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip`
  * 样本总库路径（解包载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_47a5467c35b34a28.dmg`
  * 本地解包路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\47a5467c35b34a28\47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg`
