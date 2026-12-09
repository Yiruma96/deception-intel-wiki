# [事件] 越南冒充公安以行政区划调整诱装仿冒VNeID恶意APK盗转案

* **攻击类型**：政府权威冒充社工诱导 · 恶意移动应用侧载与设备接管盗转
* **活跃时间与地区**：2025 年 7 月 1 日起（越南省级行政区划合并决议生效，全国调整为 28 省 6 市共 34 个省级行政单位；越南公安部 2025 年 7 月 5 日发布预警）· 越南全国
* **涉事软件与样本**：仿冒越南国家电子身份应用 `VNeID`（「ĐỊNH DANH ĐIỆN TỬ」）及公安部公共服务门户应用（「CỔNG DỊCH VỤ CÔNG BỘ CÔNG AN」）；高仿 Google Play 下载页托管于钓鱼域名 `dichvucong.gvgov.com`（虚假标注开发者「Bộ tài nguyên môi trường」）；另含引导移动端配置描述文件安装的仿冒下载页；原文未披露具体包名与样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充基层公职人员精准致电引流

* **行为序列与强迫交互**：
  1. 攻击者借 2025 年 7 月 1 日越南省级行政区划合并生效之机，使用普通手机号码或虚拟总机向民众拨打电话，冒充社区警官、新设乡/坊人民委员会干部或户籍管理人员。
  2. 通话中先准确报出预先获取的受害人个人资料以建立权威可信度，随即以行政机构变更为由要求受害人配合线上更新信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充乡/坊人民委员会干部或社区警官，通知行政机构调整并要求按指引更新个人新信息（原文：`"giả mạo danh nghĩa cơ quan, tổ chức giới thiệu là cán bộ Ủy ban xã/phường, cảnh sát khu vực… thông báo về việc thay đổi bộ máy hành chính, đề nghị người dân cập nhật thông tin mới."`）。

#### 阶段 2：诱导访问仿冒商店页并安装恶意应用

* **行为序列与强迫交互**：
  1. 攻击者向受害人发送外部钓鱼链接，诱使其打开高仿 Google Play 商店页面（如 `dichvucong.gvgov.com` 上架的「CỔNG DỊCH VỤ CÔNG BỘ CÔNG AN」）或仿冒「ĐỊNH DANH ĐIỆN TỬ」页面。
  2. 引导受害人点击「Cài đặt」（安装）下载携带恶意代码的仿冒 VNeID 或公共服务应用；在移动端仿冒页中还附带红色图文提示，催促用户在下载后进入系统设置完成描述文件安装。
* **真实诱骗原话 / 界面文案**：

> **【仿冒下载页界面文案（源自报告实景截图）】**
> * 仿冒应用名称：`"ĐỊNH DANH ĐIỆN TỬ"`（电子身份认证）、`"CỔNG DỊCH VỤ CÔNG BỘ CÔNG AN"`（公安部公共服务门户）；主按钮 `"Cài đặt"`（安装）。
> * 仿冒下载页安装指引框：`"Mẹo cài đặt ứng dụng... 1. Nhấp vào Cho phép để quay lại màn hình nền sau khi cài đặt miễn phí / 2. Nhấp vào Cài đặt di động >> Chung >> Mô tả tệp >> rồi cài đặt."`（应用安装提示：1. 点击“允许”以在免费安装后返回桌面；2. 点击“手机设置 >> 通用 >> 描述文件 >> 然后安装”。）
>
> **【原文转述话术】**
> * 要求民众访问其提供的链接或安装含恶意代码的仿冒 VNeID 及公共服务应用（原文：`"yêu cầu người dân truy cập vào đường dẫn do chúng cung cấp hoặc cài đặt ứng dụng VNeID, dịch vụ công giả mạo có chứa mã độc."`）。

![阶段 2 实景（报告原图）：仿冒「ĐỊNH DANH ĐIỆN TỬ」应用下载页及引导进入系统设置安装描述文件的红色提示框](../../../../assets/report_screenshots/p1_perm/bocongan-gov-vn-8dc08a7ffd_313282cf.png)

![阶段 2 实景（报告原图）：托管于 dichvucong.gvgov.com 的高仿 Google Play「公安部公共服务门户」恶意下载页](../../../../assets/report_screenshots/p1_perm/bocongan-gov-vn-8dc08a7ffd_61bc64f3.png)

#### 阶段 3：夺取设备控制权与生物特征/核验诱导

* **行为序列与强迫交互**：
  1. 受害人访问恶意链接或安装仿冒应用后，恶意代码随即接管手机控制权。
  2. 攻击者继续通过电话逐步指令受害人配合操作，借核验流程诱导其注视手机屏幕以配合采集面部生物识别数据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 夺取设备控制权后持续以操作指引诱导受害人配合流程，伺机套取银行 OTP 验证码并诱使其注视手机屏幕采集生物特征数据（原文：`"tiếp tục dẫn dụ người dân làm theo hướng dẫn để tìm cách lấy mã OTP tài khoản ngân hàng hoặc dụ người dân nhìn vào điện thoại nhằm lấy dữ liệu sinh trắc học"`）。

#### 阶段 4：截获金融认证凭据与资金盗转

* **行为序列与强迫交互**：
  1. 攻击者利用已获得的设备控制权截获银行一次性动态密码（OTP），并结合骗取的面部生物识别数据通过金融身份校验。
  2. 直接操作或接管受害人银行账户完成资金盗转收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bộ Công an Việt Nam：Cảnh báo thủ đoạn lừa đảo cài ứng dụng VNeID giả mạo](https://bocongan.gov.vn/bai-viet/canh-bao-thu-doan-lua-dao-cai-ung-dung-vneid-gia-mao-d22-t45880)
