---
sha256: fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3
family: "UnknownFamily"
package: "com.bafraawva.tosljjouv"
app_name: "Play Store"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-24 10:06:17"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.bafraawva.tosljjouv（`fb61404d33ac`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3/](https://bazaar.abuse.ch/sample/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3/)
- **基础元数据**：文件名 `fb.apk` | 体积 `4,488,031` B | 标签 `apk, hydra, signed` | 首次捕获 `2024-07-24 10:06:17`
- **包结构与壳层特征**：应用名 `Play Store` | `minSdk=26` / `targetSdk=29` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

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
- `com.bafraawva.tosljjouv.bot.PermissionsActivity`
- `com.bafraawva.tosljjouv.core.injects_core.Screen`
- `com.bafraawva.tosljjouv.bot.components.locker.LockerActivity`
- `com.bafraawva.tosljjouv.bot.components.locker.LockerActivity$DummyActivity`
- `com.bafraawva.tosljjouv.MainActivity`
- `com.bafraawva.tosljjouv.MainActivity2`
- `com.bafraawva.tosljjouv.bot.components.screencast.ScreencastStartActivity`
- `com.bafraawva.tosljjouv.WebViewActivity`
- `com.bafraawva.tosljjouv.bot.sms.ComposeSmsActivity`

### Services（前 10 个）
- `com.bafraawva.tosljjouv.bot.components.injects.system.FullscreenOverlayService`
- `com.bafraawva.tosljjouv.bot.components.commands.NLService`
- `com.bafraawva.tosljjouv.bot.components.injects.system.InjAccessibilityService`
- `com.viewer.portal.service.HostService`
- `com.bafraawva.tosljjouv.bot.components.socks5.Socks5ProxyService`
- `com.bafraawva.tosljjouv.bot.components.screencast.ScreencastService`
- `com.bafraawva.tosljjouv.core.PeriodicJobService`
- `com.bafraawva.tosljjouv.bot.sms.HeadlessSmsSendService`
- `com.bafraawva.tosljjouv.core.injects_core.Worker`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://a.vmall.com/app/`
- `http://account-v6.sogou.com`
- `http://account.sogou.com`
- `http://aiinput-v6.shouji.sogou.com`
- `http://aiinput.shouji.sogou.com`
- `http://android.profile2.pinyin.sogou.com/wubi/plan/system`
- `http://api-android-v6.shouji.sogou.com`
- `http://api-android.shouji.sogou.com`
- `http://api.shouji.sogou.com/v1/app/cate`
- `http://api.shouji.sogou.com/v1/app/info?app_id=`
- `http://api.shouji.sogou.com/v1/app/mobile_auth?`
- `http://api.shouji.sogou.com/v1/app/share_info?`
- `http://api.shouji.sogou.com/v1/dict/tipsinfo`
- `http://api.shouji.sogou.com/v1/ts/feedback`
- `http://api.shouji.sogou.com/v3/app/home_page?first_open=`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 无障碍, 服务, update, 更新, password, pin, otp, install, overlay, chrome, security, verify, bank, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
