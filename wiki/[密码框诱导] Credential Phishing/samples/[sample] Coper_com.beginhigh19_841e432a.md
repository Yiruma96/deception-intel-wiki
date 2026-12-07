---
sha256: 841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04
family: "Coper"
package: "com.beginhigh19"
app_name: "Chrome"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-04-06 06:09:24"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\841e432a41b96250\\\\841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Coper__841e432a41"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["accessibility_gesture_automation", "screen_capture_mediaprojection"]
coercion_mechanisms: ["accessibility_grant_lure", "device_admin_grant_lure"]
evasion_techniques: ["minimal_payload_assets", "multi_dex_layout"]
solvable_layers: ["SG", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] Coper / com.beginhigh19（`841e432a41b9`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/841e432a41b96250/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\841e432a41b96250\841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk`)
> - 加密归档包：[841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Coper__841e432a41](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Coper__841e432a41) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Coper__841e432a41`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04/](https://bazaar.abuse.ch/sample/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04/)
- **基础元数据**：文件名 `841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk` | 体积 `189,275` B | 标签 `apk, coper` | 首次捕获 `2026-04-06 06:09:24`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=21` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 26 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.beginhigh19.p049p`
- `com.beginhigh19.p059j`
- `com.beginhigh19.p059u`
- `com.beginhigh19.p025p`
- `com.beginhigh19.p085x`
- `com.beginhigh19.p057t`
- `com.beginhigh19.p079j`
- `com.beginhigh19.p036n`
- `com.beginhigh19.p025i`
- `com.beginhigh19.p016j`
- `com.beginhigh19.p036o`
- `com.beginhigh19.p075b`

### Services（前 10 个）
- `com.beginhigh19.p042w`
- `com.beginhigh19.p044i`
- `com.beginhigh19.p073f`
- `com.beginhigh19.p095e`
- `com.beginhigh19.p041i`
- `com.beginhigh19.p027d`
- `com.beginhigh19.p054v`
- `com.beginhigh19.p071p`
- `com.beginhigh19.p025n`
- `com.beginhigh19.p067x`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, install, overlay, chrome, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — password/login/webview 三处文本命中提示存在 WebView 登录面，但没有页面与 URL 佐证，SG 只能部分可解。
- **落盘二进制精确校验**：`SHA-256 = 841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//841e432a41b96250//841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.apk)

**实证复核摘要**：Coper 银行木马：189KB、3 个 dex 的精简载荷，实测具备无障碍服务、手势注入、节点遍历与 MediaProjection 虚拟屏能力，并命中 password/login/webview 文本；包内没有 HTML 资产与 URL，覆盖层登录面只能作为能力推断，静态审计止于元数据与字符串边界。

**本地磁盘实测证据锚点**：
- APK 为 189,275 字节、3 个 dex；a11y 命中包含 dispatchGesture、AccessibilityNodeInfo，并出现 MediaProjection/createVirtualDisplay。
- ui_pwd_hits 命中 password/login/webview，但 html_assets、urls 为空，没有实际出现的登录页与 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入密码框诱导并涉及覆盖层叙述，但 ground_truth 没有 HTML 资产与 URL，password/login/webview 仅为字符串级命中，登录页或覆盖层并未实际出现。
- ground_truth 未提供 total_dex_bytes 与 likely_packed_or_zero_dex 字段，结合 APK 仅 189,275 字节、13 个条目，静态深度判定需保守处理。
<!-- CLAUDE_AUDIT_END -->
