# [事件] Android AOSP OTA升级包ZIP签名校验绕过缺陷（Quarkslab）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 AOSP OTA 升级包 ZIP 签名校验绕过缺陷（RecoverySystem.verifyPackage）  
> **漏洞/事件标识**：`Quarkslab — AOSP OTA Signature Verification Bug` ｜ **公开日期**：2025-04-08 ｜ **采集批次**：`Hop 235A`（`v9.4.5`）

## 1. 核心机制与权限边界绕过分析
Quarkslab 披露 AOSP 系统框架函数 `android.os.RecoverySystem.verifyPackage` 在校验 OTA 升级包 ZIP 归档签名注释块与完整性时存在的逻辑缺陷：在特定解析边界下可绕过前置签名校验，威胁依赖系统 OTA 更新校验的终端固件完整性防线。

## 2. 界面诱骗与交互利用面（§0）
依托用户对“官方系统更新包本地升级”界面的天然信任，削弱系统级安装包验签屏障。

## 3. 端侧行为序列
1. 攻击者构造包含特定结构畸变的 OTA 更新 ZIP 归档文件。
2. 诱导本地更新流程或受控更新客户端调用 `RecoverySystem.verifyPackage` 执行前置签名校验。
3. 利用解析差异绕过预期 ZIP 完整性校验，威胁后续恢复或更新引擎执行边界。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装“官方离线系统安全升级包/救砖包”诱导用户在系统本地升级入口手动选择安装。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 及时合并 AOSP 安全补丁修复 `verifyPackage` ZIP 解析校验，并仅允许通过官方签名加密通道拉取 OTA 更新。 |
| **HSDR（端侧检测响应）** | 监测系统更新客户端处理非官方下载目录来源的异常结构 OTA ZIP 升级包。 |
| **page-tagger（界面识别）** | 拦截提供所谓“第三方免等待官方系统更新离线包”的非官方下载论坛与钓鱼站点。 |
| **3B Agent（端侧智能体）** | 对从未知外部来源导入本地系统更新入口的异常归档文件执行强签名与结构一致性复核。 |

## 6. 一手来源与溯源证据
- [Quarkslab (2025-04-08) — A Small Bug in the Signature Verification of AOSP OTA Packages](https://blog.quarkslab.com/aosp_ota_signature_bug.html)
