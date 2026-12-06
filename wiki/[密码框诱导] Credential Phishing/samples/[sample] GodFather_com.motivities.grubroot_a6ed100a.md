---
sha256: a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782
family: "GodFather"
package: "com.motivities.grubroot"
app_name: ""
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-04-06 06:08:18"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a6ed100ae42e4fda\\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\GodFather__a6ed100ae4"
sample_on_disk: true
---

# [样本剖析] GodFather / com.motivities.grubroot（`a6ed100ae42e`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a6ed100ae42e4fda/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a6ed100ae42e4fda\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk`)
> - 加密归档包：[a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__a6ed100ae4](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/GodFather__a6ed100ae4) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__a6ed100ae4`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/](https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/)
- **基础元数据**：文件名 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` | 体积 `4,134,252` B | 标签 `apk, GodFather, signed` | 首次捕获 `2026-04-06 06:08:18`
- **包结构与壳层特征**：应用名 `` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 7 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.motivities.grubroot.selffertility`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.motivities.grubroot.smitten`
- `com.motivities.grubroot.illuviums`
- `com.motivities.grubroot.truthfully`

### Services（前 10 个）
- `com.motivities.grubroot.tatouays`
- `com.motivities.grubroot.Collier`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
