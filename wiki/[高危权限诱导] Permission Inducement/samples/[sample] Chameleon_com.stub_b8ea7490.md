---
sha256: b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451
family: "Chameleon"
package: "com.stub"
app_name: "Employee CRM"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-09-27 19:22:43"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\b8ea74902684dcce\\\\b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\Chameleon__b8ea749026"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["webview_login_lure", "sideload_install"]
coercion_mechanisms: ["fake_crm_login", "install_prompt"]
evasion_techniques: ["tiny_stub_payload", "remote_html_asset"]
solvable_layers: ["SG", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] Chameleon / com.stub（`b8ea74902684`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b8ea74902684dcce/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8ea74902684dcce\b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk`)
> - 加密归档包：[b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Chameleon__b8ea749026](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/Chameleon__b8ea749026) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Chameleon__b8ea749026`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451/](https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451/)
- **基础元数据**：文件名 `Employee CRM.apk` | 体积 `3,162,578` B | 标签 `Android, apk, banking, Chameleon, dropper, signed` | 首次捕获 `2024-09-27 19:22:43`
- **包结构与壳层特征**：应用名 `Employee CRM` | `minSdk=24` / `targetSdk=31` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 2 项权限）
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.stub.webview.MainActivity`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://crmlogin.info`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, install, chrome`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 静态层面同时命中 AccessibilityService、REQUEST_INSTALL_PACKAGES、WebView 登录页资产与可疑域名 hxxps://crmlogin[.]info，具备 SG 可判信号。
- **落盘二进制精确校验**：`SHA-256 = b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//b8ea74902684dcce//b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.apk)

**实证复核摘要**：该样本为 10KB 级单 dex 的轻量存根，静态可见无障碍服务声明、安装包权限、WebView 登录页资产与远端域名，与“高危权限诱导”跟踪口径一致。但 dex 体量极小且未做动态触发验证，无法确证其真实诱导流程与无障碍滥用是否被实际激活，结论限于静态元数据与行为边界。

**本地磁盘实测证据锚点**：
- APK 仅含 1 个 dex（总 10,396 字节）与 17 个条目，内置 assets/iluqsryxvf.html，且 ui_pwd_hits 命中 password/login/webview，指向 WebView 承载的伪造登录页。
- 静态命中 AccessibilityService 与 REQUEST_INSTALL_PACKAGES，并提取到远端域名 hxxps://crmlogin[.]info，符合“伪装员工 CRM 登录诱导安装”的路径。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 flags 含 PERM_NO_A11Y，但 ground_truth 的 a11y_and_perm_hits 明确含 AccessibilityService，二者矛盾。
- 标注 family 为 Chameleon，但实测仅 17 个条目、单 dex 10,396 字节，更像存根/投递壳而非完整家族样本。
<!-- CLAUDE_AUDIT_END -->
