---
sha256: da23528bfd2f678fe81686b6b8c24102a4fe9b481b400b133fcfe4ae146db7aa
family: "UnknownFamily"
package: "net.bdvtrl.nvjas.zj90"
app_name: "Wedding Invitation"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-12-02 10:16:10"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / net.bdvtrl.nvjas.zj90（`da23528bfd2f`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/da23528bfd2f678fe81686b6b8c24102a4fe9b481b400b133fcfe4ae146db7aa/](https://bazaar.abuse.ch/sample/da23528bfd2f678fe81686b6b8c24102a4fe9b481b400b133fcfe4ae146db7aa/)
- **基础元数据**：文件名 `HYPERPROX.apk` | 体积 `1,569,332` B | 标签 `` | 首次捕获 `2026-12-02 10:16:10`
- **包结构与壳层特征**：应用名 `Wedding Invitation` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 15 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.netshield.vpn.service.vpn.LandingShell`
- `com.netshield.vpn.service.vpn.RelayActivity`
- `com.netshield.vpn.service.vpn.ConnectActivity`

### Services（前 10 个）
- `com.netshield.vpn.service.vpn.SideloadWatcher`
- `com.netshield.vpn.service.vpn.TunnelService`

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
- 后续深度分析建议：可将该解压样本 `da23528bfd2f678fe81686b6b8c24102a4fe9b481b400b133fcfe4ae146db7aa.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
