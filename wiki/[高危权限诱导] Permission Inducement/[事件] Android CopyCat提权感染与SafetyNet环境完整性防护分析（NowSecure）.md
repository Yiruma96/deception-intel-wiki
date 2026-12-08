# [事件] Android CopyCat提权感染与SafetyNet环境完整性防护分析（NowSecure）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 CopyCat 提权感染 1,400 万设备与 SafetyNet 完整性防护机制分析  
> **漏洞/事件标识**：`NowSecure — CopyCat Malware & SafetyNet Attestation` ｜ **公开日期**：2017-08-03 ｜ **采集批次**：`Hop 238A`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
NowSecure 结合 **CopyCat** 恶意软件感染 1,400 万台 Android 设备（其中约 800 万台被静默 Root）的案例，剖析高危提权后门如何绕过全部应用层权限弹窗窃取金融凭据与记录击键，并强调高敏银行/支付应用接入系统级完整性证明（SafetyNet / Play Integrity）校验设备是否被篡改的必要性。

## 2. 界面诱骗与交互利用面（§0）
通过第三方渠道打包热门应用诱导安装，后台静默提权接管系统而不暴露常规权限异常。

## 3. 端侧行为序列
1. 用户从非官方渠道下载被二次打包的热门应用并完成安装。
2. 恶意载荷利用系统漏洞在后台静默提权 Root 并持久化驻留系统分区。
3. 凭借 Root 权限绕过所有应用沙箱与权限框，直接窃取银行敏感文件或记录输入。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托热门免费游戏或破解工具二次打包诱骗下载，后台静默完成提权接管。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 高敏金融与支付客户端必须接入 Play Integrity / 硬件级完整性校验，并在检出已 Root 或篡改环境时执行强风控降级。 |
| **HSDR（端侧检测响应）** | 监测非官方渠道安装包在运行期触发异常提权行为或尝试向 `/system` 分区写入持久化载荷。 |
| **page-tagger（界面识别）** | 对非官方第三方应用市场及提供“去广告/破解版”热门应用的下载页实施高危拦截。 |
| **3B Agent（端侧智能体）** | 检测到终端完整性证明失效且存在可疑驻留进程访问金融数据时立即触发高危隔离告警。 |

## 6. 一手来源与溯源证据
- [NowSecure (2017-08-03) — Android Apps Tested and Google SafetyNet Attestation API](https://www.nowsecure.com/blog/2017/08/03/android-apps-google-safetynet-attestation-api/)
