# [事件] Black Hat Europe 2025 Silence On macOS基于MALET 46540样本揭示93%未签名执行现状、osascript内存盲区与Santa CEL阻断假密码框规则

* **攻击类型**：macOS 执行前检查与运行时脚本审计盲区 · ClickFix 终端复制粘贴绕过 Gatekeeper/公证校验、`osascript` 内存脚本渲染假系统密码框窃密、已签名恶意证书长周期潜伏与跨架构变种逃逸
* **活跃时间与地区**：2025 年 12 月 10 日（Black Hat Europe 2025 披露，Godwin Attigah 与 Obinna Igbe 演讲；引用 2021 年 Reddit 加密货币失窃受害案例及 2022 年 12 月–2024 年 12 月朝鲜 AppleJeus 证书潜伏周期与 2023–2025 年 macOS 企业增长数据） · 全球 macOS 企业与个人设备（报告引用行业数据：macOS 全球 PC 市场份额增长至 9.1%，约四分之三美国大型企业正在扩大 Apple 设备使用；早期加密资产受害者单起损失超 **12 万美元**及 **17,000 美元 ETH**；开源 macOS 恶意数据集 **MALET** 收录 **89,255** 个 Mach-O 二进制，含 **44,804** 个恶意样本、**44,457** 个零检出未捕获样本与 **25,835** 个高置信度良性样本；在 **46,540** 个恶意样本统计口径中高达 **93%** 为未签名代码，强制要求“仅允许签名代码”可缓解 **96%** 威胁；已签名恶意软件平均存活窗口期达 **182.4 天**，DPRK AppleJeus 活动证书自签发至吊销长达 **721 天**）
* **涉事软件与样本**：
  * **分析工具与数据集**：开源跨平台静态特征提取工具 **Katalina**（`katalinaware`）、**MALET**（MAcmaLwaredatasET）数据集、开源安全框架 **Santa**（Binary Authorization / File Access Authorization / CEL）、**KnockKnock**
  * **恶意家族与 C2 框架**：窃密木马（Stealers，macOS 第一大威胁群体，包括 Lazarus 等 APT 亦标配窃密模块）、朝鲜 **AppleJeus**（CISA `AA21-048A`，Team ID：`AGN79H7MTU`）、**Cobalt Strike / Geacon**（Go 语言实现，Cluster 121 自动 YARA 命中 82 个样本含 5 个 VT 0/64 零检出，检出率区间 `{1, 29}/64`）、**Sliver**、**Metasploit**（Python Meterpreter / Mettle）、**"Thomas Parfums" 跨架构混淆样本**（`thomas.parfums`，Team ID：`J97GLQ5KW9`，SwiftUI + Combine）
  * **披露样本 MD5 哈希、包名、证书与 Team ID**：
    * ClickFix / `osascript` 脚本与社会工程样本：MD5 `09be60c161ed0404b730fd906b178635`
    * Katalina 示例吊销证书样本：MD5 `d8508b3c7ba4f2b9ed1cf3ff28fd6b83`（Bundle ID：`com.tauri.awesome`，Team ID：`4JD8PRGDX9`，签名机构：`TANGENT TECHNOLOGIES PRIVATE LIMITED`，签发者：`Apple Root CA`，证书序列号：`768dadc0332a889c`，吊销时间：`2024-09-10T02:12:01Z`，Notarization：`not_found`，Entitlement：`com.apple.security.hardened-runtime`）
    * Thomas Parfums 对比样本：ARM64 恶意样本 MD5 `7f49e4d8d658c0b2535b0f605f0711ea`（14/60 AV 检出）vs 结构完全一致的 x86_64 样本 MD5 `fcf35ef387f9175cbd1806e5ff718529`（0/60 AV 检出）
    * Cobalt Strike / Geacon 漏报样本：`4f901f1759acc5120ab93f6be5dd9f56`（Retrohunt 未检出示例）、`0fa1e9ca90f6e93deac5ffec75de01f9`
    * Sliver 原生 Mach-O 样本：`56f01992624fd153f9a4469426a73fec`
    * Metasploit 样本：`2e88c6331b8027886d555549c2ee005f`
    * DPRK 持久化样本：MD5 `47e7b297f020d53f7de7dc0f450e262d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 终端社工引流直接穿透 Gatekeeper 与公证校验

* **行为序列与强迫交互**：
  1. 传统认知假设 macOS Gatekeeper 会拦截所有从互联网下载的未签名或未公证（Notarization）代码，但研究基于 MALET **46,540** 枚恶意样本实测证实，**93%** 的 macOS 恶意代码仍以**未签名**状态成功执行。
  2. 攻击者结合社会工程诱导（**ClickFix** 模式，关联样本 MD5 `09be60c161ed0404b730fd906b178635`），诱导目标用户在浏览器或指引页面复制恶意命令行，并粘贴到 macOS **Terminal（终端）** 中手动执行；或直接诱导用户剥离扩展属性（`xattr` removal）。
  3. 经由 Terminal 复制粘贴执行的脚本命令完全绕开了浏览器下载隔离标记与 Gatekeeper 静态签名/Apple 公证票据（Notarization Ticket）校验与 XProtect 扫描，实现无阻落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 ClickFix 页面的逐字诱导文案，仅确认攻击者通过 ClickFix 社会工程诱导用户向 Terminal 复制粘贴脚本以绕过 Gatekeeper 与静态公证检查。

#### 阶段 2：滥用原生签名解释器 `osascript` 制造内存盲区并弹出假密码框

* **行为序列与强迫交互**：
  1. 与 Windows 具备 AMSI（Antimalware Scan Interface）不同，**macOS 缺乏系统级内存脚本内容扫描接口**。
  2. 攻击脚本在终端启动后，直接调用 macOS 系统内置合法签名的 `/usr/bin/osascript` 二进制程序来执行内存中的 AppleScript 载荷。
  3. 传统安全工具与 EDR 仅能观测到合法系统程序 `osascript` 进程在运行，却对其内存中的脚本正文处于完全盲区；同时，由于 macOS 原生管控（Gatekeeper/TCC）缺乏基于命令行参数上下文的阻断能力，攻击者得以调用 `osascript` 构造带有 `display dialog` 与 `password` 参数的伪造系统密码输入框（Fake Password Prompt），诱导受害者主动输入管理员或系统登录口令。
* **真实诱骗原话 / 界面文案**：原文未披露假密码框弹窗内展示的具体文字，仅从 Santa 阻断规则中披露恶意 `osascript` 命令行参数显式包含 `display dialog` 与 `password` 关键字以伪造密码提示框。

#### 阶段 3：高危凭证批量收割与持久化驻留

* **行为序列与强迫交互**：
  1. 窃密木马（Stealers）已成为 macOS 第一大恶意软件群体，甚至包括 Lazarus 在内的 APT 组织也将窃密功能作为标准模块内置。一旦获取受害者通过假密码框输入的口令或直接读取用户态文件，恶意载荷即定向收割四类核心敏感资产：
     * **系统钥匙串（System Keychain）**
     * **浏览器 Cookie**（例如 `/Users/*/Library/Application Support/Google/Chrome/*/Cookies`）
     * **云平台与单点登录凭证（Cloud/SSO Tokens，如 Okta 与 AWS 令牌，用于向企业云环境横向移动，即 The Cloud Pivot）**
     * **加密货币钱包（Crypto Wallets，如 Metamask 等）**
  2. 无论是普通窃密木马还是 APT 载荷，在持久化阶段呈现高度趋同的机制复用，涵盖 `LaunchAgents`、`LaunchDaemons`、`Login Items`、`Dylib Hijacking`、Kernel Ext（Kext）、System Ext、App Scripting、Browser Ext、Plist Mods 与 SIMBL。例如在朝鲜恶意样本（MD5 `47e7b297f020d53f7de7dc0f450e262d`）中，程序先通过 `_getuid()` 判断是否具备 root 权限，若为 0 则写入 `/Library/LaunchDaemons/com.%s.agent.plist`，否则写入用户目录下的 `~/Library/LaunchAgents/com.%s.agent.plist`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：已签名证书长窗口潜伏、跨架构漏报与基于 Santa CEL 的参数级拦截

* **行为序列与强迫交互**：
  1. 对于剩余约 7% 的已签名 macOS 恶意样本，研究测算其平均有效作战窗口期（从证书签发/首现到被吊销）高达 **182.4 天**；其中朝鲜 **AppleJeus** 行动（Team ID：`AGN79H7MTU`）使用的恶意证书从 2022 年 12 月签发、2023 年 9 月首次出现在 VirusTotal 到 2024 年 12 月被吊销，潜伏窗口长达 **721 天**。此外，同一开发者（Team ID：`J97GLQ5KW9`，`thomas.parfums`）编译的结构一致样本中，ARM64 版本检出率为 14/60，而 x86_64 版本在 VirusTotal 上竟呈现 **0/60** 零检出。
  2. 面对原生防线在 `osascript` 参数评估与脚本社工拦截上的缺失，报告提出利用开源框架 **Santa** 新增的 **CEL（Common Expression Language）** 上下文表达式能力与文件访问控制（File Access Authorization）实施端侧防线补齐：一方面锁定 Chrome Cookies 与 SSH 密钥等敏感路径拒绝非授权进程读取，另一方面在 `/usr/bin/osascript` 启动瞬间直接检查命令行参数是否同时包含 `display dialog` 与 `password`，精准阻断假密码框弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Santa 阻断假密码框（CEL 上下文规则）与核心凭证路径保护规则**：
  ```yaml
  # Santa Rule: Block Fake Password Prompts
  rule_type: BINARY
  policy: BLOCK
  identifier: /usr/bin/osascript
  custom_msg: "Blocked fake password prompt attempt"
  # CEL Expression to inspect arguments
  cel_expression: |
    args.contains('display dialog') &&
    args.contains('password')
  ```
  ```xml
  <!-- Mitigation: Block Access to Known Credentials (ChromeCookies) -->
  <key>ChromeCookies</key>
  <dict>
      <key>Paths</key>
      <array>
          <dict>
              <key>Path</key>
              <string>/Users/*/Library/Application Support/Google/Chrome/*/Cookies</string>
              <key>IsPrefix</key>
              <true/>
          </dict>
      </array>
  </dict>
  ```

* **朝鲜恶意样本持久化反编译逻辑（MD5：`47e7b297f020d53f7de7dc0f450e262d`）**：
  ```c
  uVar1 = _getuid();
  if (uVar1 == 0) {
      ___sprintf_chk(local_418, 0, 0x400, "/Library/LaunchDaemons/com.%s.agent.plist", local_518);
  }
  else {
      if (local_550 == 0) {
          local_5f8 = "";
      }
      else {
          local_5f8 = *(char **)(local_550 + 0x30);
      }
      ___sprintf_chk(local_418, 0, 0x400, "%s/Library/LaunchAgents/com.%s.agent.plist", local_5f8, local_518);
  }
  ```

* **Katalina 静态结构与签名元数据解析示例（MD5：`d8508b3c7ba4f2b9ed1cf3ff28fd6b83`）**：
  ```json
  "machoHeader": {
    "magic": "64-bit MachO",
    "cpuType": "Amd64",
    "headerFileType": "EXECUTE",
    "flags": ["NoUndefs"]
  },
  "codeSignature": {
    "bundleId": "com.tauri.awesome",
    "teamId": "4JD8PRGDX9"
  },
  "certificates": [
    {
      "serialNumber": "768dadc0332a889c",
      "subjectOrg": "TANGENT TECHNOLOGIES PRIVATE LIMITED",
      "isCertificateRevoked": true,
      "revokedAt": "2024-09-10T02:12:01Z"
    }
  ],
  "notarization": {
    "status": "not_found"
  },
  "entitlements": {
    "com.apple.security.hardened-runtime": ...
  }
  ```

* **基于结构共现自动生成的 Cobalt Strike / Geacon YARA 规则（Cluster 121）**：
  ```yara
  rule cooccurrence_group_121_just_macho {
      meta:
          description = "Malware detection..."
      strings:
          $s2 = "main/sysinfo.IsHighPriv"
          $s3 = "main/sysinfo.GetComputerName"
          $s12 = "main/sysinfo.GeaconID"
          $s16 = "github.com/imroc/req.(*bodyWrapper)"
      condition:
          // Mach-O Magic Bytes
          (uint32(0) == 0xfeedface or ...) and ...
  }
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silence On macOS - Black Hat Europe 2025](https://i.blackhat.com/BH-EU-25/eu-25-Godwin-Silence-On-macOS.pdf)
