# 三维几何网络的球谐系数坐标协议

通道 l 为 0 到 4，m=-l..l，复基使用带 Condon–Shortley 相位的正交归一球谐。实基 m>0 为 sqrt(2)*(-1)^m*Re(Y_lm)，m<0 为 sqrt(2)*(-1)^m*Im(Y_l|m|)，m=0 不变。复数以 [实,虚] 存放。frame 的三列是输入坐标轴在世界系中的单位向量，允许 det 为 ±1。每个多重度的 parity 是反演的固有特征值，空间变换按正旋转和反演的表示理解。对值为复数的分量按复线性基变换约定表示。
耦合系数是标准 Clebsch–Gordan，满足 l 三角范围和 p=p_left*p_right，采用 Condon–Shortley 约定。标量不变量订阅只接收 l=0、p=+1。tensor 依 [批, 多重度, m] 给出。共享参数的图身份由 weights 指定。梯度用复数的实内积，即 Re(sum(conj(a)*b))。
upstream_by_read 的键是 reads 中从零开始的请求位置，可将多个读口的伴随同时提交。每个值内部以复数对按 m 排序。
