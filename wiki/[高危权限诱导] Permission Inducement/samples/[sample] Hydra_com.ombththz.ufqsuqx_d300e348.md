---
sha256: d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e
family: "Hydra"
package: "com.ombththz.ufqsuqx"
app_name: "BAWAG PSK Security"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-07-20 12:39:37"
analyzed_at: 2026-12-03
---

# [样本剖析] Hydra / com.ombththz.ufqsuqx（`d300e348a236`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/](https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/)
- **基础元数据**：文件名 `bawag.apk` | 体积 `6,464,527` B | 标签 `apk, Hydra, signed` | 首次捕获 `2026-07-20 12:39:37`
- **包结构与壳层特征**：应用名 `BAWAG PSK Security` | `minSdk=19` / `targetSdk=24` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 23 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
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
- `com.ombththz.ufqsuqx.bot.components.locker.LockerActivity`
- `com.ombththz.ufqsuqx.bot.components.locker.LockerActivity$DummyActivity`
- `com.ombththz.ufqsuqx.core.injects_core.Screen`
- `com.ombththz.ufqsuqx.bot.components.screencast.UnlockActivity`
- `com.ombththz.ufqsuqx.bot.sms.ComposeSmsActivity`
- `com.ombththz.ufqsuqx.bot.PermissionsActivity`
- `com.ombththz.ufqsuqx.MainActivity`
- `com.ombththz.ufqsuqx.bot.components.screencast.ScreencastStartActivity`

### Services（前 10 个）
- `com.ombththz.ufqsuqx.bot.sms.HeadlessSmsSendService`
- `com.ombththz.ufqsuqx.core.PeriodicJobService`
- `com.ombththz.ufqsuqx.bot.components.socks5.Socks5ProxyService`
- `com.ombththz.ufqsuqx.bot.components.commands.NLService`
- `com.ombththz.ufqsuqx.bot.components.injects.system.InjAccessibilityService`
- `com.ombththz.ufqsuqx.core.injects_core.Worker`
- `info.pluggabletransports.dispatch.service.DispatchVPN`
- `org.torproject.android.service.OrbotService`
- `com.ombththz.ufqsuqx.bot.components.screencast.ScreencastService`
- `info.pluggabletransports.dispatch.service.DispatchService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://100.69.205.47/authHint.htm?apiList=`
- `http://127.0.0.1`
- `http://h5.m.taobao.com/awp/core/detail.htm?id=%s`
- `http://hz.pre.tbusergw.taobao.net/gw.do`
- `http://hz.tbusergw.taobao.net/gw.do`
- `http://imgcache.qq.com/channel/mini_app/upgrade.html`
- `http://jsbridge/`
- `http://localhost`
- `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/first-open-link`
- `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/links`
- `http://localhost/agc/apigw/dlm/dlm-service/v2/usage/repeat-open-link`
- `http://localhost/agc/apigw/oauth2/v1/token`
- `http://localhost/agc/apigw/router`
- `http://login.m.taobao.com/cooperation/bindLogin.htm?code=%s&IBB=%s&appkey=%s`
- `http://login.m.taobao.com/qrcodeShow.htm?appKey=%s&from=bcqrlogin`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, 验证码, wallet, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
