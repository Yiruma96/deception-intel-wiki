---
sha256: 570236c37ccf8270b369308b6ad4a975a02a4fcd562507e2bba1e26e74c95648
family: "UnknownFamily"
package: "unknown"
app_name: ""
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-12-02 10:17:15"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / unknown（`570236c37ccf`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/570236c37ccf8270b369308b6ad4a975a02a4fcd562507e2bba1e26e74c95648/](https://bazaar.abuse.ch/sample/570236c37ccf8270b369308b6ad4a975a02a4fcd562507e2bba1e26e74c95648/)
- **基础元数据**：文件名 `DS-APP-PKG-latest-1201.apk` | 体积 `1,624,618` B | 标签 `signed` | 首次捕获 `2026-12-02 10:17:15`
- **包结构与壳层特征**：应用名 `` | `minSdk=` / `targetSdk=` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 0 项权限）
- 未检出清单级高危权限（可能为壳层动态加载或非标准包）

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.netshield.vpn.service.vpn.LandingShell`
- `com.netshield.vpn.service.vpn.RelayActivity`
- `com.netshield.vpn.service.vpn.InvoicePopupActivity`
- `com.netshield.vpn.service.vpn.ConnectActivity`
- `com.netshield.vpn.service.vpn.DeveloperGuideActivity`
- `com.netshield.vpn.service.vpn.PdfErrorActivity`

### Services（前 10 个）
- `com.netshield.vpn.service.vpn.TunnelService`
- `com.netshield.vpn.service.vpn.SideloadWatcher`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://instagram.com/`
- `http://instagram.com/_u/`
- `http://ip-api.com/`
- `http://maps.google.co.in/maps?q=`
- `http://www.linkedin.com/profile/view?id=`
- `https://api.shopiroller.com/`
- `https://cloud.squidex.io/api/content/denememobiroller/app`
- `https://extreme-ip-lookup.com/`
- `https://identity.applyze.com`
- `https://legacy.mobiroller.com`
- `https://m.youtube.com/user/mobiroller`
- `https://mobiroller.api.applyze.com/`
- `https://mobiroller.com`
- `https://my.mobiroller.com/Register`
- `https://myapi.mobiroller.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, wallet, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `570236c37ccf8270b369308b6ad4a975a02a4fcd562507e2bba1e26e74c95648.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
