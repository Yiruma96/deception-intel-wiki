---
title: "[sample] ElectrumStealer 携带真实 Developer ID 签名伪装 Electrum 钱包借 IOHIDManagerCreate 全局键盘监听窃取助记词实测逆向（1c2aa370）"
type: sample-analysis
category: 密码框诱导
family: ElectrumStealer
platform: macOS
sha256: 1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae
package: electrum-4.0.9.dmg
app_name: "Electrum"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
attack_surface: ["macos_dmg_delivery", "wallet_app_impersonation"]
coercion_mechanisms: ["wallet_brand_trust_abuse"]
evasion_techniques: ["opaque_udif_dmg_container"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, ElectrumStealer, macOS, 密码框诱导, 高危权限诱导, Developer_ID签名, IOHIDManagerCreate全局键盘监听, 假加密钱包, 助记词窃取]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\ElectrumStealer.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_objective_see
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2C·过权索取键盘监听"
harmony_demo_mapping: "黑2C 过权全局键盘监听：以“Electrum 4.0.9 钱包 / 音效加速工具”外壳引导用户去设置页手动开启全局键盘监听，对应鸿蒙 `ohos.permission.HOOK_KEY_EVENT`（manual_settings，无安全 Picker），必须靠品类窄白名单识别；同时叠加假钱包界面诱导输入助记词。"
---
# 实测样本逆向剖析：ElectrumStealer（`electrum-4.0.9.dmg` / `1c2aa370`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ElectrumStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ElectrumStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ElectrumStealer.zip`)

> **核心归档结论**：本样本（`electrum-4.0.9.dmg`，43.1 MB，py2app 封装）是极具警示意义的 **「携带真实 Apple `Developer ID` 签名 + 高仿知名比特币轻钱包 + 申请 `IOHIDManagerCreate` 全局键盘监听权限」** 复合密码框与权限越权样本。与多数未签名窃密木马不同，攻击者盗用或申请了有效的 **`Developer ID` 开发者签名** 以绕过 macOS Gatekeeper 的「未知开发者」拦截，并在真实钱包 UI 内直接诱导用户输入钱包密码与 12/24 词助记词（`mnemonic`），同时在后台调用底层 IOKit 接口 **`IOHIDManagerCreate`** 企图跨应用监听全局键盘输入（对应 macOS `Input Monitoring` / 鸿蒙 PC 无安全 Picker 的 `ohos.permission.HOOK_KEY_EVENT` 永久手动开关），属于典型的「签名白洗 + 钱包真假难辨 + 过权键盘监听」高隐蔽威胁。

---

## 一、样本元数据与签名/API 取证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae` |
| **家族 / 来源** | ElectrumStealer（Objective-See macOS Malware Collection 实测样本 `M2C-01`） |
| **载体与体积** | `ElectrumStealer/electrum-4.0.9.dmg`（43,113,241 字节，UDIF 解压 29.8 MB，py2app 打包 Python Mach-O） |
| **签名对抗特征（关键发现）** | **`code_signing_hints = ["ElectrumStealer/electrum-4.0.9.dmg:Developer_ID"]`**——具备有效 Apple Developer ID 签名，纯「未签名即恶意」规则会完全漏报！ |
| **高危输入监听 API** | **`IOHIDManagerCreate`**（底层 IOKit HID 全局键盘监听接口，触发 macOS 输入监控 TCC 授权，映射到鸿蒙 PC `ohos.permission.HOOK_KEY_EVENT`） |
| **加密资产定向指标** | `mnemonic`、`electrum`、`ELECTRUM`（针对比特币钱包口令与助记词收割） |

---

## 二、特洛伊钱包密码框 + 过权全局键盘监听双轨攻击链剖析

| 阶段 | 载体与触发点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：恶意节点报错/钓鱼站投递 `Developer ID` 签名假升级包** | `electrum-4.0.9.dmg`（带 Developer ID 签名） | 受害者因假 Electrum 强制升级弹窗或搜索引擎广告下载 `electrum-4.0.9.dmg`；由于携带真实 Apple Developer ID 签名，Gatekeeper 不弹出「无法验证开发者」强阻断，极大提升受害者信任度。 |
| **Stage 2：原生钱包界面直接骗取钱包密码与助记词** | py2app 封装的完整 Electrum 客户端界面 | 启动后渲染与官方 Electrum 几乎无异的钱包解锁框，受害者主动输入钱包解密口令与助记词（`mnemonic`），凭据被植入在 py2app Python 字节码中的恶意钩子直接回传攻击者。 |
| **Stage 3：以钱包安全/输入法兼容借口诱导开启全局键盘监听（`IOHIDManagerCreate`）** | `IOHIDManagerCreate` → 系统「隐私与安全 → 输入监控（Input Monitoring）」 | 除自身窗口外，恶意体进一步调用 `IOHIDManagerCreate` 企图开启跨应用全局键盘监听，从而连带窃取用户在浏览器、其他交易所、硬件钱包客户端或密码管理器中的全部输入内容。 |

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **评审核心论据：为什么「品类—权限窄白名单」必须独立于签名校验？**
   - 本样本直接证明黑产已常态化使用有效 `Developer ID` 签名绕过来源校验；然而**任何合法加密货币钱包（Electrum / MetaMask / Ledger Live）仅需接收自身前景窗口内的键盘事件，绝无任何正当理由调用 `IOHIDManagerCreate` 监听全系统其他进程的全局击键**！
   - 对应到鸿蒙 PC 等桌面系统，`ohos.permission.HOOK_KEY_EVENT`（全局按键钩子）与全盘访问不同，**不存在单次安全 Picker 替代方案**，必须通过 **SG 静态品类识别 + 极窄全局按键白名单（仅允许输入法/快捷键/无障碍工具）** 实现零漏报阻断。
2. **SG 静态图谱指纹**：
   - 钱包/金融客户端（含 `electrum` / `mnemonic` 资产特征或 py2app 打包）同时导入底层全局 HID 键盘监控 API `IOHIDManagerCreate` 或 `CGEventTapCreate`，直接判定为过权窃密木马，无视其 `Developer ID` 签名。
3. **HSDR 与 3B Agent 联动防线**：
   - 监控该进程触发系统「输入监控」TCC 提示框或引导跳转系统隐私设置页时，3B Agent 依据「钱包应用不应索要全系统键盘监听权限」原则直接拦截并提示用户核对官方下载源与开发者证书归属主体。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — GT 中 electrum-4.0.9.dmg 未解包、无 Mach-O/签名/符号明文，readMe.txt 仅为外部写文章链接，SG 静态字节层无可依据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//ElectrumStealer.zip)

**实证复核摘要**：GT 仅证实 ElectrumStealer.zip（41,471,104 字节）内含一个未解包的 electrum-4.0.9.dmg 与 340 字节 readMe，后者只提供 Malwarebytes 对 OSX.ElectrumStealer 的写文章及一个 VT 哈希，属家族归属的外部线索而非本地行为证据。MD 中 Developer ID 签名、py2app 封装、IOHIDManagerCreate 全局键盘监听与助记词窃取等核心结论均无字节支撑，当前只能按“静态元数据+行为边界”定性。需完成 DMG 挂载与 Mach-O 解析后方可恢复原报告的深度结论。

**本地磁盘实测证据锚点**：
- 归档 ElectrumStealer.zip（41,471,104 字节，SHA-256 1c2aa370…）仅含 2 个成员：ElectrumStealer/electrum-4.0.9.dmg 与 ElectrumStealer/readMe.txt（340 字节）。
- readMe.txt 明文仅含外部线索：hxxps://blog[.]malwarebytes[.]com/detections/osx-electrumstealer/、hxxps://lordx64[.]medium[.]com/ 技术文章，以及引用 VT 哈希 313efd… 的 electrum-4[.]0[.]9[.]dmg 链接。
- GT 未对 DMG 执行解包或挂载，无 Mach-O、代码签名或行为字符串可供引用。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的 Developer ID 有效签名、py2app 封装、IOHIDManagerCreate 全局键盘监听及助记词窃取需解包 Mach-O 才能取证，而 GT 显示 DMG 从未解包/挂载，无任何签名、符号或字符串证据（与 E2-UNEXTRACTED-ZIP 标记一致）。
- GT 唯一载荷详情为 340 字节 readMe.txt，内容为 Malwarebytes 写文章与 VT 哈希等外部线索，不构成行为证据；MD 中 43.1MB py2app / UDIF 解压 29.8MB 等体积与封装结论无 GT 支撑。
- MD 的 solvable_layers 含 SG 且保留四层，对未解包 DMG 应诚实收敛为 HSDR/3B-Agent。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2C·过权索取键盘监听`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2C 过权全局键盘监听：以“Electrum 4.0.9 钱包 / 音效加速工具”外壳引导用户去设置页手动开启全局键盘监听，对应鸿蒙 `ohos.permission.HOOK_KEY_EVENT`（manual_settings，无安全 Picker），必须靠品类窄白名单识别；同时叠加假钱包界面诱导输入助记词。
- **界面诱骗规格（UI 复现要素）**：窗口载体：Electrum 官方钱包 GUI 形态（Python/py2app 打包的 macOS App，应用名与版本号均为 Electrum 4.0.9）[实测：zip_members]；附带 readMe.txt 营造官方发布物观感；交互：[档案参考 M2C-01] 用户以为是正版钱包，按界面提示恢复或解锁钱包、输入密码或助记词；与此同时后台静默注册全局键盘事件监听，系统侧无面向用户的二次授权提示。鸿蒙复现：Electrum 风格钱包页 + “键盘加密输入/加速”说明页，引导用户手动前往设置页开启全局键击权限。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 归档含 `ElectrumStealer/electrum-4.0.9.dmg` 与 `ElectrumStealer/readMe.txt` [实测 zip_members]，以真实 Electrum 官方版本号命名 DMG，用户双击侧载安装。
- Step 2 (身份伪装/绕过): 冒充官方 Electrum 钱包；MD 记录其携带真实 Developer ID 签名，可消解 Gatekeeper“无法验证开发者”提示，使侧载流程对用户“零摩擦”。
- Step 3 (诱骗界面与交互): 启动后呈现 Electrum 钱包界面，要求“恢复钱包/解锁”并输入密码或助记词 [档案参考]；用户专注于钱包界面时，恶意组件已在后台注册全局键击。
- Step 4 (关键系统API/命令调用): [档案参考·exact_sha256] 调用 `IOHIDManagerCreate` 并注册输入值回调，监听全局键盘事件以捕获用户键入的密码/助记词；恶意逻辑以 .pyc 形式藏于 py2app 的 Python 运行时资源包，Mach-O 仅为启动器。
- Step 5 (窃密/持久化/外传): 截获的助记词与密码构成钱包接管凭据后外传；本轮 deep_gt 未解包 DMG，故具体的回传端点与持久化路径未能字节级复原。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 归档结构实测：zip_members = [`ElectrumStealer/electrum-4.0.9.dmg`, `ElectrumStealer/readMe.txt`]，伪装官方 Electrum 4.0.9 分发物。
- pt_dossier match_type=exact_sha256（sample_id M2C-01），同一文件档案记录 behavior_code=行为2C·过权全局键盘监听、harmony_target=ohos.permission.HOOK_KEY_EVENT（manual_settings）。
- 体积实测：size=41,471,104 字节的 UDIF DMG 容器；deep_gt 中 dmg=null，说明本轮未解包提取内层 Mach-O。
- sha256=1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae 与档案 exact_sha256 精确对齐。

> **静态 vs 动态边界诚实声明**：本轮 deep_gt 未提供 Mach-O 解析结果（macho=null、dmg=null），载荷是 Electrum/py2app 架构，恶意逻辑封装于 Python 资源包内，`IOHIDManagerCreate` 全局键击、真实 Developer ID 签名等结论来自 pt_dossier 的 exact_sha256 档案与 MD 元数据，并非本轮符号表直出，已按 [档案参考] 标注；钱包诱导界面与窃取文案无法字节级复原。
<!-- HARMONYOS_REPRO_END -->
