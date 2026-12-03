---
sha256: 169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f
family: "UnknownFamily"
package: "com.ambervault.krymora5839"
app_name: "​Х​а​л​ва​-​Со​в​ком​б​а​н​к"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:41:47"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / com.ambervault.krymora5839（`169756ed63e8`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f/](https://bazaar.abuse.ch/sample/169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f/)
- **基础元数据**：文件名 `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk` | 体积 `1,940,761` B | 标签 `android, apk, banker, FUD-build, mamont, unpacked` | 首次捕获 `2026-12-02 06:41:47`
- **包结构与壳层特征**：应用名 `​Х​а​л​ва​-​Со​в​ком​б​а​н​к` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 31 项权限）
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
- `com.ambervault.krymora5839.Hopabakopa`
- `com.ambervault.krymora5839.Dunasafesa`
- `com.ambervault.krymora5839.Turejaqaka`
- `com.ambervault.krymora5839.Saqosogupu`
- `com.ambervault.krymora5839.Hamititadu`
- `com.ambervault.krymora5839.Kikulupuki`
- `com.ambervault.krymora5839.Hanarokame`
- `com.ambervault.krymora5839.Miqipodobi`
- `com.ambervault.krymora5839.Tocoqalaje`
- `com.ambervault.krymora5839.Lagacaruhi`
- `com.ambervault.krymora5839.Pudijukeka`
- `com.ambervault.krymora5839.Lataheqafo`

### Services（前 10 个）
- `com.ambervault.krymora5839.Nabolinebu`
- `com.ambervault.krymora5839.Gifunicoci`
- `com.ambervault.krymora5839.Famijorisa`
- `com.ambervault.krymora5839.Sasotituba`
- `com.ambervault.krymora5839.Maquhonofu`
- `com.ambervault.krymora5839.Disifunebi`
- `com.ambervault.krymora5839.Qasubiniko`
- `com.ambervault.krymora5839.Tedokudelo`
- `com.ambervault.krymora5839.Heropubuqo`
- `com.ambervault.krymora5839.Bebehemoru`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, cvv, otp, usdt, install, overlay, security, verify, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
