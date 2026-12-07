---
sha256: 810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e
family: "Hydra"
package: "com.pkuanumwk.vxoygooio"
app_name: "Play Store"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-04-03 06:49:43"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\810926f89430144f\\\\810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_hybrid_app_package", "custom_zip_compression"]
coercion_mechanisms: ["no_verified_permission_ui"]
evasion_techniques: ["custom_zip_compression", "hybrid_framework_assets"]
solvable_layers: ["HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Hydra / com.pkuanumwk.vxoygooio（`810926f89430`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/810926f89430144f/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\810926f89430144f\810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk`)
> - 加密归档包：[810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/](https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/)
- **基础元数据**：文件名 `Play_Store.apk` | 体积 `6,453,112` B | 标签 `apk, Hydra, signed` | 首次捕获 `2026-04-03 06:49:43`
- **包结构与壳层特征**：应用名 `Play Store` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 28 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.pkuanumwk.vxoygooio.core.injects_core.Screen`
- `com.pkuanumwk.vxoygooio.bot.components.screencast.ScreencastStartActivity`
- `com.pkuanumwk.vxoygooio.bot.PermissionsActivity`
- `com.pkuanumwk.vxoygooio.bot.components.locker.LockerActivity`
- `com.pkuanumwk.vxoygooio.WebViewActivity`
- `com.pkuanumwk.vxoygooio.MainActivity`
- `com.pkuanumwk.vxoygooio.bot.components.locker.LockerActivity$DummyActivity`
- `com.pkuanumwk.vxoygooio.MainActivity2`
- `com.pkuanumwk.vxoygooio.bot.sms.ComposeSmsActivity`

### Services（前 10 个）
- `com.pkuanumwk.vxoygooio.bot.components.commands.NLService`
- `com.pkuanumwk.vxoygooio.bot.components.injects.system.InjAccessibilityService`
- `com.viewer.portal.service.HostService`
- `com.pkuanumwk.vxoygooio.bot.components.socks5.Socks5ProxyService`
- `com.pkuanumwk.vxoygooio.bot.components.screencast.ScreencastService`
- `com.pkuanumwk.vxoygooio.core.injects_core.Worker`
- `com.pkuanumwk.vxoygooio.core.PeriodicJobService`
- `com.pkuanumwk.vxoygooio.bot.sms.HeadlessSmsSendService`
- `com.pkuanumwk.vxoygooio.bot.components.injects.system.FullscreenOverlayService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://a.m.taobao.com/`
- `http://ab.alipay.com/agreement/contract.htm`
- `http://abroad.apilocate.amap.com/mobile/binary`
- `http://apilocate.amap.com/mobile/binary`
- `http://cdn-mum.alibabachengdun.com/sg7sX1/rYxU/pDDw/`
- `http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&`
- `http://dualstack-a.apilocate.amap.com/mobile/binary`
- `http://dualstack-arestapi.amap.com/v3/geocode/regeo`
- `http://h5.m.taobao.com`
- `http://h5.m.taobao.com/tusou/album/index.html`
- `http://h5.m.taobao.com/tusou/history.html`
- `http://h5.m.taobao.com/tusou/image_editor/index.html`
- `http://h5.m.taobao.com/tusou/index.html`
- `http://item.taobao.com/item.htm`
- `http://login.m.taobao.com/minisdk/login.htm`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, wallet, seed, install, overlay, chrome, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 解析失败且无实测权限诱导 UI；混合框架资产本身不构成诱导，应用名伪装仅属 MD 声明，SG 不作盲标。
- **落盘二进制精确校验**：`SHA-256 = 810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//810926f89430144f//810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk)

**实证复核摘要**：6.45 MB APK 为单 dex、无 so，打包 11 个 Weex/Rax、支付宝 PHA、微信 JS-SDK 类混合前端资产，首条目非标准压缩 0x1521 致解包失败。MD 的 Hydra 银行木马与无障碍能力未获实测支持，按规则归档为零无障碍投递器，并保留混合框架重打包疑点。

**本地磁盘实测证据锚点**：
- 实测 6,453,112 字节、apk_entries=515，单 classes.dex、无 so，含 v1 签名文件 META-INF/ANDROID.RSA，sha256 与 MD 一致
- 含 11 个 hybrid 前端资产，首条目压缩方法为 0x1521（非标准），解包报压缩方法不支持，行为不可达

**自查纠偏记录（较旧版报告修正项）**：
- html_assets 为 11 个 hybrid 前端资产（raxpkg.js、weex-rax-extra-api.js、pha-bridge.js、wetaofollow.js、amc-*.js 等），命名与 Weex/Rax、支付宝 PHA、微信 JS-SDK 等商业混合框架一致，与 MD 的 Hydra 银行木马能力描述缺少数值对应，需解析修复后复核
- MD 的无障碍/设备管理器能力未见实测支持（批次 PERM_NO_A11Y），解析失败无法裁决
- 包名 com.pkuanumwk.vxoygooio 与应用名 Play Store 仅见 MD，ground_truth 未提供
<!-- CLAUDE_AUDIT_END -->
