---
sha256: 5c875925204c794222e17780adb0ee76f81456435066badfb72826ec85e63745
family: "UnknownFamily"
package: "com.ambervault.krymora5839"
app_name: "​Х​а​л​ва​-​Со​в​ком​б​а​н​к"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:35:36"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.ambervault.krymora5839（`5c875925204c`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/5c875925204c794222e17780adb0ee76f81456435066badfb72826ec85e63745/](https://bazaar.abuse.ch/sample/5c875925204c794222e17780adb0ee76f81456435066badfb72826ec85e63745/)
- **基础元数据**：文件名 `Kaiten_h_banker_5c875925204c.apk` | 体积 `3,181,217` B | 标签 `accessibility, apk, badpack, banker, RU, signed, sms-stealer` | 首次捕获 `2026-12-02 06:35:36`
- **包结构与壳层特征**：应用名 `​Х​а​л​ва​-​Со​в​ком​б​а​н​к` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 36 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `x.mf.VYOZtq3QS4t`
- `x.mf.E7xw1LHIsQlUZP0h`
- `x.mf.V52GtIn8FgpW`
- `x.mf.RVtWjLTRH1YbWX`
- `x.mf.OfPUaB0PW2Jo4mz`
- `x.mf.Sjmz0744F6z`
- `x.mf.B14yjGhgqej`
- `x.mf.Sp0v85oTDsSSFK`
- `x.u7y9q.qi02c.rrg`
- `x.c5m1.s6c.mw`
- `x.mf.J5BqjMu6xf9hY`
- `x.mf.HBrjYTOPLGHU`

### Services（前 10 个）
- `com.ambervault.krymora5839.Disifunebi`
- `x.mf.LIxFNAwJDtzk4I`
- `com.ambervault.krymora5839.Qasubiniko`
- `x.mf.Tdh9U3G7xIOR`
- `com.ambervault.krymora5839.Tedokudelo`
- `x.xm0kf.kbvg.yz`
- `com.ambervault.krymora5839.Heropubuqo`
- `x.eaj.leg.mf9`
- `com.ambervault.krymora5839.Maquhonofu`
- `x.mf.M0cWA4uWWW`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`password, 密码, pin, cvv, usdt, install, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `5c875925204c794222e17780adb0ee76f81456435066badfb72826ec85e63745.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
