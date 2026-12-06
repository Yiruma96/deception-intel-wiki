---
title: "[sample] Android_Coper_2026Feb_ChromeDualSignedNP_dbcf1e78（2026-02-03 Coper仿Google Chrome银行木马：Android Debug+南京NP双签名+libuoIN.so原生加载+无障碍与设备管理）"
category: 高危权限诱导
platform: Android/APK
family: Coper
sha256: dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379
archive_sha256: d3480477a5504a746782ebf3b7f11d89fd394a4407acf8a53096f8d570422cd3
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dbcf1e78a34e7428\dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_native_packer_loader
coercion_mechanisms:
  - google_chrome_brand_impersonation
  - accessibility_and_admin_dual_induction
evasion_techniques:
  - dual_certificate_android_debug_plus_nanjing_np
  - native_so_unpacking_libuoin_so
  - sdk33_restricted_settings_evasion
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] Android_Coper_2026Feb_ChromeDualSignedNP_dbcf1e78（2026-02-03 Coper仿Google Chrome银行木马：Android Debug+南京NP双签名+libuoIN.so原生加载+无障碍与设备管理）

> **一句话画像**：**2026-02-03** 在野捕获的 `Coper` 银行木马实样（`e5b7d3d_foto_9W`，1.17 MB，`SDK 33`）：仿冒 **`Google Chrome`** 名称但使用随机包名 `com.soongrowy`，声明 38 项权限（同时挂钩无障碍服务 `com.soongrowy.p021k` 与设备管理器），内嵌原生壳库 `libuoIN.so` 且罕见携带 **`Android Debug` + 中国南京 NP 管理器（`CN=np, L=南京`）双证书签名**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Coper` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `e5b7d3d_foto_9W` / `2026-02-03` / `1,172,695` 字节 |
| 包名 / 显示名 / TargetSDK | `com.soongrowy` / `'Google Chrome'` / `SDK 33` |
| 权限数 / 无障碍 / 设备管理 / VPN | `38` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US; Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| 本地解包实体路径 | [dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dbcf1e78a34e7428/dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dbcf1e78a34e7428\dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.apk`) |
| 本地加密归档包（密码 `infected`） | [dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`) |
| 挂载主事件档案 | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实际攻击手法与静态逆向实证

- **双证书重打包供应链指纹**：静态提取签名块检出两枚并存证书——通用调试证书 `CN=Android Debug` 与国内逆向重打包工具默认证书 `CN=np, L=南京, ST=江苏, C=中国`，直接实证国际 `Coper` 银行木马二次加壳/重打包产业链。
- **原生库动态解壳 + 双权限防卸载**：内置 `libuoIN.so` 规避纯 DEX 特征匹配，并同步声明无障碍服务、`DeviceAdmin`、`REQUEST_DELETE_PACKAGES`、`READ/RECEIVE/SEND/BROADCAST_SMS` 与 `CALL_PHONE`，构建完整短信劫持与防卸载闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_native_packer_loader`
  - 诱导/胁迫机制：`google_chrome_brand_impersonation, accessibility_and_admin_dual_induction`
  - 规避与对抗特征：`dual_certificate_android_debug_plus_nanjing_np, native_so_unpacking_libuoin_so, sdk33_restricted_settings_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中「显示名仿冒 `Google Chrome` 却非 `com.android.chrome`」+「`Android Debug` 与 `CN=np` 异常双签」+「无障碍+设备管理双组件」三维强规则。
  - **HSDR（高敏行为识别）**：监控 `libuoIN.so` 运行期动态释放载荷及通过无障碍自授 SMS/防删权限的时序链。
  - **page-tagger / 3B-Agent**：在 Chrome 伪装授权引导页拦截针对 Android 13（`SDK 33`）受限设置的拆盾指引话术。
