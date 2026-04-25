import os
import networkx as nx #xuất hình
import matplotlib.pyplot as plt #trực quan hóa dữ liệu

class do_thi:
    def __init__(self, tong_so_dinh, co_huong=False):
        self.so_dinh = tong_so_dinh  # lưu số lượng đỉnh
        self.co_huong = co_huong  # kiểm tra đồ thị có hướng hay không
        self.danh_sach_canh = []  # danh sách chứa tất cả các cạnh
        self.ma_tran_ke = [[0] * tong_so_dinh for _ in range(tong_so_dinh)]  # ma trận kề ban đầu là 0

    def them_mot_canh(self, diem_dau, diem_cuoi, trong_so):
        self.danh_sach_canh.append((diem_dau, diem_cuoi, trong_so))  # thêm cạnh vào danh sách
        self.ma_tran_ke[diem_dau][diem_cuoi] = trong_so  # cập nhật ma trận kề
        if not self.co_huong:  # nếu là đồ thị vô hướng
            self.ma_tran_ke[diem_cuoi][diem_dau] = trong_so  # cạnh hai chiều
        #MA TRAN KE
    def in_cac_cach_bieu_dien(self):
        print("\033[1;36m\n--- Ma trận kề ---\033[0m")
        for hang in self.ma_tran_ke:
            print("\033[1;32m" + " ".join(f"{so:4}" for so in hang) + "\033[0m")
        #DANH SACH KE
        print("\033[1;36m\n--- Danh sách kề ---\033[0m")
        for i in range(self.so_dinh):
            cac_nha_hang_xom = []
            for j in range(self.so_dinh):
                if self.ma_tran_ke[i][j] != 0:
                    cac_nha_hang_xom.append(f"(nối với {j}, nặng {self.ma_tran_ke[i][j]})")
            print(f"\033[1;33mĐỉnh {i}: \033[0m\033[1;32m" + ", ".join(cac_nha_hang_xom) + "\033[0m")
            
        print("\033[1;36m\n--- Danh sách cạnh ---\033[0m")
        for diem_dau, diem_cuoi, trong_so in self.danh_sach_canh:
            print(f"\033[1;32m{diem_dau} đi đến {diem_cuoi} : mất {trong_so}\033[0m")
        #XUAT HINH
    def xuat_file_hinh_png(self):
        G = nx.DiGraph() if self.co_huong else nx.Graph()
        G.add_weighted_edges_from(self.danh_sach_canh)
        pos = nx.spring_layout(G)
        plt.figure(figsize=(8, 6))
        nx.draw(G, pos, with_labels=True, node_color='lightgreen', font_weight='bold', node_size=700)
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
        plt.savefig("dothi.png")
        plt.close()
        print("\033[1;32m\nĐã tạo file dothi.png thành công.\033[0m")
        #BFS
    def duyet_chieu_rong_bfs(self, diem_bat_dau):
        da_di_qua = [False] * self.so_dinh  #mảng theo dõi những đỉnh đã thăm
        hang_doi = [diem_bat_dau]  #hàng đợi chứa đỉnh cần xử lý
        da_di_qua[diem_bat_dau] = True  #đánh dấu đỉnh khởi đầu
        ket_qua = []  #kết quả duyệt
        while len(hang_doi) > 0:  #lặp đến khi hàng đợi rỗng
            diem_hien_tai = hang_doi.pop(0)  #lấy đỉnh đầu từ hàng đợi
            ket_qua.append(str(diem_hien_tai))  #thêm vào kết quả
            for hang_xom in range(self.so_dinh):  #duyệt các đỉnh hàng xóm
                co_duong_di = self.ma_tran_ke[diem_hien_tai][hang_xom] != 0  #kiểm tra có cạnh nối
                chua_tung_den = not da_di_qua[hang_xom]  #kiểm tra chưa thăm
                if co_duong_di and chua_tung_den:  #nếu cả hai điều kiện đúng
                    hang_doi.append(hang_xom)  #thêm vào hàng đợi
                    da_di_qua[hang_xom] = True  #đánh dấu là đã thăm
        print("\033[1;36mKết quả BFS: \033[0m\033[1;32m" + " -> ".join(ket_qua) + "\033[0m")
        #DFS
    def duyet_chieu_sau_dfs(self, diem_bat_dau):
        da_di_qua = [False] * self.so_dinh  #mảng theo dõi những đỉnh đã thăm
        ket_qua = []  #kết quả duyệt
        def di_sau_vao_trong(diem):  #hàm đệ quy duyệt sâu
            da_di_qua[diem] = True  #đánh dấu đã thăm
            ket_qua.append(str(diem))  #thêm vào kết quả
            for hang_xom in range(self.so_dinh):  #duyệt các đỉnh hàng xóm
                co_duong_di = self.ma_tran_ke[diem][hang_xom] != 0  #kiểm tra có cạnh nối
                chua_tung_den = not da_di_qua[hang_xom]  #kiểm tra chưa thăm
                if co_duong_di and chua_tung_den:  #nếu cả hai điều kiện đúng
                    di_sau_vao_trong(hang_xom)  #gọi đệ quy
        di_sau_vao_trong(diem_bat_dau)
        print("\033[1;36mKết quả DFS: \033[0m\033[1;32m" + " -> ".join(ket_qua) + "\033[0m")
        #KIEM TRA DO THI HAI PHIA
    def kiem_tra_do_thi_hai_phia(self):
        mau_sac = [-1] * self.so_dinh  #-1 = chưa tô màu
        for i in range(self.so_dinh):  #duyệt tất cả các đỉnh
            if mau_sac[i] == -1:  #nếu chưa tô màu
                hang_doi = [i]  #bắt đầu từ đỉnh này
                mau_sac[i] = 1  #tô màu 1
                while len(hang_doi) > 0:  #lặp đến khi hàng đợi rỗng
                    diem_hien_tai = hang_doi.pop(0)  #lấy đỉnh từ hàng đợi
                    for hang_xom in range(self.so_dinh):  #duyệt các đỉnh hàng xóm
                        if self.ma_tran_ke[diem_hien_tai][hang_xom] != 0:  #nếu có cạnh
                            if mau_sac[hang_xom] == -1:  #nếu chưa tô màu
                                mau_sac[hang_xom] = 1 - mau_sac[diem_hien_tai]  #tô màu ngược
                                hang_doi.append(hang_xom)  #thêm vào hàng đợi
                            elif mau_sac[hang_xom] == mau_sac[diem_hien_tai]:  #nếu cùng màu
                                print("\033[1;31mKết luận: Không phải đồ thị hai phía.\033[0m")
                                return
        print("\033[1;32mKết luận: Hợp lệ, đây là đồ thị hai phía.\033[0m")
        #DIJKSTRA
    def tim_duong_ngan_nhat_dijkstra(self, diem_bat_dau):
        vo_cuc = float('inf')  #vô cực dùng để đánh dấu
        khoang_cach = [vo_cuc] * self.so_dinh  #mảng khoảng cách ban đầu
        khoang_cach[diem_bat_dau] = 0  #khoảng cách từ chính nó bằng 0
        da_chot_ket_qua = [False] * self.so_dinh  #mảng kiểm tra đã xác định
        for _ in range(self.so_dinh):
            diem_gan_nhat = -1  #đỉnh gần nhất
            kc_nho_nhat = vo_cuc  #khoảng cách nhỏ nhất
            for i in range(self.so_dinh):  #tìm đỉnh chưa xác định có khoảng cách nhỏ nhất
                if not da_chot_ket_qua[i] and khoang_cach[i] < kc_nho_nhat:  #nếu chưa xác định và gần hơn
                    diem_gan_nhat = i  #cập nhật
                    kc_nho_nhat = khoang_cach[i]  #cập nhật
            if diem_gan_nhat == -1:  #nếu không tìm được
                break
            da_chot_ket_qua[diem_gan_nhat] = True  #đánh dấu đã xác định
            for hang_xom in range(self.so_dinh):  #duyệt các đỉnh hàng xóm
                do_dai_duong = self.ma_tran_ke[diem_gan_nhat][hang_xom]  #lấy độ dài cạnh
                co_duong = do_dai_duong != 0  #kiểm tra có cạnh không
                chua_chot = not da_chot_ket_qua[hang_xom]  #kiểm tra chưa xác định
                if co_duong and chua_chot:  #nếu cả hai điều kiện đúng
                    kc_di_duong_vong = khoang_cach[diem_gan_nhat] + do_dai_duong  #tính đường đi
                    if kc_di_duong_vong < khoang_cach[hang_xom]:  #nếu ngắn hơn
                        khoang_cach[hang_xom] = kc_di_duong_vong  #cập nhật khoảng cách
        print(f"\033[1;36m\nĐường ngắn nhất từ đỉnh {diem_bat_dau} bằng thuật toán Dijkstra:\033[0m")
        for i in range(self.so_dinh):
            if khoang_cach[i] == vo_cuc:
                print(f"\033[1;31m -> Đến {i}: Không có đường đi\033[0m")
            else:
                print(f"\033[1;32m -> Đến {i}: Mất {khoang_cach[i]} đơn vị\033[0m")
        #KRUSKAL
    def tim_cay_khung_nho_nhat_kruskal(self):
        canh_da_xep_thu_tu = sorted(self.danh_sach_canh, key=lambda c: c[2])  # sắp xếp cạnh theo trọng số
        nguoi_dai_dien = list(range(self.so_dinh))  # mảng union-find
        def tim_truong_nhom(diem):  # tìm thành phần gốc
            if nguoi_dai_dien[diem] == diem:  # nếu là gốc
                return diem  # trả về
            nguoi_dai_dien[diem] = tim_truong_nhom(nguoi_dai_dien[diem])  # nén đường
            return nguoi_dai_dien[diem]  # trả về gốc
        tong_chi_phi = 0  # tổng chi phí
        print("\033[1;36m\nChọn cạnh để ghép theo Kruskal:\033[0m")
        for diem_dau, diem_cuoi, trong_so in canh_da_xep_thu_tu:  # duyệt cạnh theo thứ tự
            truong_nhom_1 = tim_truong_nhom(diem_dau)  # tìm gốc của đỉnh đầu
            truong_nhom_2 = tim_truong_nhom(diem_cuoi)  # tìm gốc của đỉnh cuối
            if truong_nhom_1 != truong_nhom_2:  # nếu hai đỉnh thuộc thành phần khác
                print(f"\033[1;32m Ghép {diem_dau} với {diem_cuoi} (phí: {trong_so})\033[0m")  # in ra
                tong_chi_phi += trong_so  # cộng chi phí
                nguoi_dai_dien[truong_nhom_1] = truong_nhom_2  # gộp hai thành phần
        print(f"\033[1;33mTổng chi phí toàn hệ thống: {tong_chi_phi}\033[0m")
        #UPDATE TAC DUONG
    def cap_nhat_tac_duong(self, diem_dau, diem_cuoi, thoi_gian_tang):
        ton_tai = False  # kiểm tra cạnh có tồn tại
        for i in range(len(self.danh_sach_canh)):  # duyệt danh sách cạnh
            u, v, w = self.danh_sach_canh[i]  # lấy thông tin cạnh
            if (u == diem_dau and v == diem_cuoi) or (not self.co_huong and u == diem_cuoi and v == diem_dau):  # tìm cạnh
                self.danh_sach_canh[i] = (u, v, w + thoi_gian_tang)  # cập nhật trọng số
                ton_tai = True  # đánh dấu tìm được
        
        if ton_tai:
            self.ma_tran_ke[diem_dau][diem_cuoi] += thoi_gian_tang
            if not self.co_huong:
                self.ma_tran_ke[diem_cuoi][diem_dau] += thoi_gian_tang
            print(f"\033[1;31mĐã phát hiện tắc đường! Tuyến {diem_dau}-{diem_cuoi} tăng thêm {thoi_gian_tang} phút.\033[0m")
        else:
            print("\033[1;31mKhông tìm thấy tuyến đường này.\033[0m")
        #APP
    def ung_dung_dat_xe(self, diem_don, diem_den):
        vo_cuc = float('inf')  # vô cực
        khoang_cach = [vo_cuc] * self.so_dinh  # khoảng cách
        truoc_do = [-1] * self.so_dinh  # lưu đỉnh trước đó
        khoang_cach[diem_don] = 0  # điểm đón khoảng cách bằng 0
        da_chot_ket_qua = [False] * self.so_dinh  # kiểm tra đã xác định

        for _ in range(self.so_dinh):
            diem_gan_nhat = -1
            kc_nho_nhat = vo_cuc
            for i in range(self.so_dinh):
                if not da_chot_ket_qua[i] and khoang_cach[i] < kc_nho_nhat:
                    diem_gan_nhat = i
                    kc_nho_nhat = khoang_cach[i]
            if diem_gan_nhat == -1:
                break
            da_chot_ket_qua[diem_gan_nhat] = True
            for hang_xom in range(self.so_dinh):
                do_dai_duong = self.ma_tran_ke[diem_gan_nhat][hang_xom]
                if do_dai_duong != 0 and not da_chot_ket_qua[hang_xom]:
                    kc_di_duong_vong = khoang_cach[diem_gan_nhat] + do_dai_duong
                    if kc_di_duong_vong < khoang_cach[hang_xom]:
                        khoang_cach[hang_xom] = kc_di_duong_vong
                        truoc_do[hang_xom] = diem_gan_nhat

        if khoang_cach[diem_den] == vo_cuc:
            print(f"\033[1;31mKhông thể tìm được đường đi từ {diem_don} đến {diem_den}.\033[0m")
            return

        duong_di = []  # lộ trình
        tam = diem_den  # bắt đầu từ điểm trả
        while tam != -1:  # lặp cho đến điểm đón
            duong_di.append(str(tam))  # thêm vào lộ trình
            tam = truoc_do[tam]  # lấy đỉnh trước đó
        duong_di.reverse()  # đảo ngược để đúng thứ tự

        tong_phut = khoang_cach[diem_den]  # tổng phút
        gio = tong_phut // 60  # chuyển sang giờ
        phut = tong_phut % 60  # phần dư là phút
        thoi_gian_str = f"{gio} giờ {phut} phút" if gio > 0 else f"{phut} phút"

        print(f"\033[1;36m\n--- Hệ thống điều phối xe ---\033[0m")
        print(f"\033[1;32mLộ trình di chuyển: \033[0m\033[1;33m" + " -> ".join(duong_di) + "\033[0m")
        print(f"\033[1;32mThời gian dự kiến: \033[0m\033[1;33m{thoi_gian_str}\033[0m")
        #BELLMAN FORD
    def tim_duong_bellman_ford(self, diem_bat_dau, diem_ket_thuc):  # hàm tìm đường bằng bellman-ford
        khoang_cach = [float('inf')] * self.so_dinh  # tạo mảng khoảng cách vô cực
        truoc_do = [-1] * self.so_dinh  # mảng lưu vết đường đi
        khoang_cach[diem_bat_dau] = 0  # điểm đầu thì khoảng cách bằng 0
        for _ in range(self.so_dinh - 1):  # lặp số đỉnh trừ đi 1 lần
            for u, v, w in self.danh_sach_canh:  # duyệt hết toàn bộ cạnh
                if khoang_cach[u] != float('inf') and khoang_cach[u] + w < khoang_cach[v]:  # nếu qua đỉnh này ngắn hơn
                    khoang_cach[v] = khoang_cach[u] + w  # cập nhật giá trị mới
                    truoc_do[v] = u  #lưu lại chặng trước
                if not self.co_huong:  #nếu là đồ thị vô hướng thì phải xét ngược lại
                    if khoang_cach[v] != float('inf') and khoang_cach[v] + w < khoang_cach[u]:  # xét chiều về
                        khoang_cach[u] = khoang_cach[v] + w  #ghi đè khoảng cách
                        truoc_do[u] = v  #nhớ lại điểm về
        if khoang_cach[diem_ket_thuc] == float('inf'):  #nếu đích đến vẫn bằng vô cực
            print(f"\033[1;31mkhông có đường đi từ {diem_bat_dau} đến {diem_ket_thuc}.\033[0m")  #báo khi không tìm thấy
            return  #kết thúc hàm
        duong_di = []  #danh sách lưu đường đi
        tam = diem_ket_thuc  #dò ngược bắt đầu từ đích
        while tam != -1:  #lặp đến khi quay về gốc
            duong_di.append(str(tam))  #đẩy các điểm vào mảng
            tam = truoc_do[tam]  #nhảy về điểm trước
        duong_di.reverse()  #lật ngược lại cho thuận chiều đi
        print(f"\033[1;32mđường đi bellman-ford: {' -> '.join(duong_di)} (tổng phí: {khoang_cach[diem_ket_thuc]})\033[0m")  # in chuỗi kết quả ra màn hình
        #PRIM
    def tim_cay_khung_prim(self):  #hàm chạy thuật toán prim tìm cây khung
        if self.so_dinh == 0: return  #tránh lỗi nếu không có đỉnh nào
        da_chon = [False] * self.so_dinh  #mảng check các đỉnh đã được nạp vào cây
        da_chon[0] = True  #mồi điểm 0 làm gốc đầu tiên
        so_canh = 0  #đếm đủ v-1 cạnh thì ngưng
        tong_chi_phi = 0  #cộng dồn chi phí các đường nối
        print("\033[1;36m\nchọn cạnh theo thuật toán prim:\033[0m")  #in tựa đề
        while so_canh < self.so_dinh - 1:  #chừng nào còn thiếu cạnh
            canh_min = float('inf')  #đặt biến tìm min vô cực
            u_chon = v_chon = -1  #hai biến chứa chốt giữ hai đầu cạnh
            for i in range(self.so_dinh):  #lục tìm trong các đỉnh
                if da_chon[i]:  #lôi các đỉnh đã nằm trong cây ra dò
                    for j in range(self.so_dinh):  #lục tiếp các đỉnh bên ngoài
                        if not da_chon[j] and self.ma_tran_ke[i][j] != 0:  #nếu chưa nằm trong cây và có kết nối
                            if self.ma_tran_ke[i][j] < canh_min:  #phát hiện trọng số bé hơn
                                canh_min = self.ma_tran_ke[i][j]  #bợ ngay giá trị bé nhất
                                u_chon, v_chon = i, j  #chốt sổ hai đỉnh này
            if u_chon == -1: break  #nếu đồ thị đứt rời thì dẹp nghỉ
            print(f"\033[1;32m ghép {u_chon} với {v_chon} (phí: {canh_min})\033[0m")  #thông báo cạnh vừa ghép
            da_chon[v_chon] = True  #nạp điểm mới vào hệ sinh thái
            tong_chi_phi += canh_min  #tính tiền
            so_canh += 1  #đánh dấu tăng thêm một cạnh
        print(f"\033[1;33mtổng chi phí prim: {tong_chi_phi}\033[0m")  #kết sổ tổng phí
        #FORD FULKERSON
    def luong_cuc_dai_ford_fulkerson(self, nguon, dich):  #hàm tìm max flow ford-fulkerson
        ma_tran_du = [hang[:] for hang in self.ma_tran_ke]  #tạo bản sao ma trận tàn dư để cắt xén
        truoc_do = [-1] * self.so_dinh  # ghi chép dấu chân đường đi
        def bfs_tim_duong(s, t):  # mượn bfs tìm đường tăng luồng
            da_tham = [False] * self.so_dinh  # xem thử đã ghé thăm chưa
            hang_doi = [s]  # lấy hàng đợi ra xài
            da_tham[s] = True  # chấm điểm bắt đầu
            while hang_doi:  # chừng nào hàng đợi chưa rỗng
                u = hang_doi.pop(0)  # bế đỉnh đầu tiên ra ngoài
                for v in range(self.so_dinh):  # ngó quanh quẩn
                    if not da_tham[v] and ma_tran_du[u][v] > 0:  # nếu chưa ghé và ống vẫn thông
                        hang_doi.append(v)  # nhét vào cuối hàng đợi
                        da_tham[v] = True  # note lại đã ghé
                        truoc_do[v] = u  # ghim lại đường đi để lát lần ngược
                        if v == t: return True  # tới đích thì trả kết quả ok
            return False  # báo là tịt ngòi
        luong_cuc_dai = 0  # chuẩn bị bình chứa nước luồng
        while bfs_tim_duong(nguon, dich):  # hễ mà còn moi ra được đường để bơm
            luong_them = float('inf')  # giả định một luồng cực lớn
            s = dich  # bắt đầu tua ngược
            while s != nguon:  # tua tới khi nào chạm gốc
                luong_them = min(luong_them, ma_tran_du[truoc_do[s]][s])  # tìm ra chỗ hẹp nhất bóp nghẹt dòng chảy
                s = truoc_do[s]  # lùi về sau
            luong_cuc_dai += luong_them  # châm thêm dòng mới vào tổng
            v = dich  # reset biến về mốc
            while v != nguon:  # lặp lại vòng tua ngược một lần nữa
                u = truoc_do[v]  # móc ra đỉnh đi trước
                ma_tran_du[u][v] -= luong_them  # trừ bớt sức chứa luồng xui
                ma_tran_du[v][u] += luong_them  # đắp vô sức chứa luồng ngược
                v = u  # lùi bước
        print(f"\033[1;32mluồng chảy mạnh nhất (max flow) từ {nguon} đến {dich} là: {luong_cuc_dai}\033[0m")  # rêu rao kết quả
        #EULER THEO HIERHOLZER
    def hierholzer(self, diem_bat_dau):  # tìm chu trình euler theo hierholzer
        mt_ke_tam = [hang[:] for hang in self.ma_tran_ke]  # clone cái map ra để đốt dần đường đi
        ngan_xep = [diem_bat_dau]  # lấy stack nhét điểm đầu vào
        chu_trinh = []  # giỏ chứa chu trình thành quả
        while ngan_xep:  # chừng nào stack vẫn còn đồ
            u = ngan_xep[-1]  # dòm lén coi đỉnh trên cùng là ai
            co_duong = False  # gắn cờ đỏ check xem có lối đi không
            for v in range(self.so_dinh):  # ngó ngang ngó dọc tìm đường
                if mt_ke_tam[u][v] != 0:  # á à thấy có cạnh
                    ngan_xep.append(v)  # tống vào stack đi tiếp
                    mt_ke_tam[u][v] = 0  # đi qua là cắt cầu rụt ván luôn chiều đi
                    if not self.co_huong: mt_ke_tam[v][u] = 0  # cắt luôn chiều về nếu vô hướng
                    co_duong = True  # giơ cờ báo có lối thoát
                    break  # break thẳng không cần nghĩ nhiều
            if not co_duong:  # cụt đường
                chu_trinh.append(ngan_xep.pop())  # móc từ stack ném thẳng vô chu trình
        chu_trinh.reverse()  # lật mặt lại vì hồi nãy nhét ngược
        print(f"\033[1;32mchu trình euler (hierholzer): {' -> '.join(map(str, chu_trinh))}\033[0m")  # khoe kết quả
        #FLEURY
    def fleury(self, diem_bat_dau):  # mò đường euler theo style fleury
        mt_ke_tam = [hang[:] for hang in self.ma_tran_ke]  # xách ma trận giả ra chơi
        duong_di = [str(diem_bat_dau)]  # mảng ghi chép hành trình
        def dem_dinh(u, mt):  # mượn hàm dfs xíu để đếm số đỉnh liên thông
            da_tham = [False] * self.so_dinh  # mảng soi vết tích
            so_luong = [0]  # bộ đếm
            def dfs_dem(x):  # lặn sâu dfs để đếm
                da_tham[x] = True  # đánh dấu chấm bài
                so_luong[0] += 1  # đếm lên
                for y in range(self.so_dinh):  # dòm coi còn ai không
                    if mt[x][y] != 0 and not da_tham[y]: dfs_dem(y)  # đi vô sâu tiếp
            dfs_dem(u)  # quất lệnh chạy
            return so_luong[0]  # ném về con số cuối
        u = diem_bat_dau  # điểm khởi hành
        so_canh_tong = sum(1 for h in self.ma_tran_ke for x in h if x != 0) // (2 if not self.co_huong else 1)  # ráng tính ra tổng số cạnh
        for _ in range(so_canh_tong):  # đếm theo từng cạnh cẩn thận
            for v in range(self.so_dinh):  # tìm hàng xóm
                if mt_ke_tam[u][v] != 0:  # nếu thấy có lối mòn
                    mt_thu_nghiem = [hang[:] for hang in mt_ke_tam]  # lôi bản nháp ra test
                    mt_thu_nghiem[u][v] = 0  # giả bộ cắt dây chiều đi
                    if not self.co_huong: mt_thu_nghiem[v][u] = 0  # giả bộ cắt dây chiều về
                    so_dinh_cu = dem_dinh(u, mt_ke_tam)  # ngó lại giang sơn lúc đầu
                    so_dinh_moi = dem_dinh(v, mt_thu_nghiem)  # ngó thử giang sơn sau khi test cắt
                    bac_u = sum(1 for x in range(self.so_dinh) if mt_ke_tam[u][x] != 0)  # tính bậc độ cứng cáp
                    if bac_u == 1 or so_dinh_moi >= so_dinh_cu - 1:  # đúng luật fleury là múc
                        mt_ke_tam[u][v] = 0  # thẳng tay chặt đi
                        if not self.co_huong: mt_ke_tam[v][u] = 0  # chặt luôn chiều về cho chắc
                        duong_di.append(str(v))  # ghi chép vô sổ
                        u = v  # cập nhật tọa độ u nhảy qua v
                        break  # dừng lại qua vòng khác
        print(f"\033[1;32mđường euler (fleury): {' -> '.join(duong_di)}\033[0m")  # gáy lên
        #XUAT RA MAN HINH
def chay_ung_dung():  # hàm chính
    print("\033[1;35m--- CHÀO MỪNG ĐẾN VỚI APP ĐỒ THỊ ---\033[0m")  
    so_dinh = int(input("\033[1;33mMời nhập số lượng đỉnh: \033[0m"))  
    so_canh = int(input("\033[1;33mMời nhập số lượng cạnh: \033[0m"))  
    kieu = int(input("\033[1;33mĐồ thị có hướng hay không? (0: không, 1: có): \033[0m")) 
    app = do_thi(so_dinh, kieu == 1)  # tạo đối tượng đồ thị
    
    print("\033[1;36mMời bạn nhập từng cạnh (u, v, w): \033[0m")
    for _ in range(so_canh):
        du_lieu = input().split()
        app.them_mot_canh(int(du_lieu[0]), int(du_lieu[1]), int(du_lieu[2]))

    while True:  # vòng lặp menu
        print("\033[1;35m\n============= MENU CHỨC NĂNG =============\033[0m")
        print("\033[1;36m1. Xem các cách biểu diễn đồ thị\033[0m")  #1
        print("\033[1;36m2. Xuất file hình đồ thị\033[0m")  # 2
        print("\033[1;36m3. Duyệt đồ thị (BFS và DFS)\033[0m")  #3
        print("\033[1;36m4. Kiểm tra tính chất 2 phía\033[0m")  #4
        print("\033[1;36m5. Tìm đường ngắn nhất bằng Dijkstra\033[0m")  #5
        print("\033[1;36m6. Tìm đường ngắn nhất bằng Bellman-Ford\033[0m")  #6
        print("\033[1;36m7. Tìm cây khung bằng Kruskal\033[0m")  #7
        print("\033[1;36m8. Báo cáo tắc đường (cập nhật độ trễ)\033[0m")  # 8
        print("\033[1;36m9. Mô phỏng đặt xe & tính thời gian\033[0m")  #9
        print("\033[1;36m10. Thuật toán Fleury (đường Euler)\033[0m")  #10
        print("\033[1;36m11. Thuật toán Hierholzer (chu trình Euler)\033[0m")  #11
        print("\033[1;36m12. Tìm cây khung bằng Prim\033[0m")  # 12
        print("\033[1;36m13. Ford-Fulkerson (luồng cực đại)\033[0m")  # 13
        print("\033[1;31m0. Lưu và thoát phần mềm\033[0m")  #out
        print("\033[1;35m==========================================\033[0m")
        lua_chon = int(input("\033[1;33mBạn muốn chọn chức năng số mấy: \033[0m"))
        if lua_chon == 1:  
            app.in_cac_cach_bieu_dien()  # in biểu diễn
        elif lua_chon == 2: 
            app.xuat_file_hinh_png()  # xuất ảnh
        elif lua_chon == 3:  
            diem_bat_dau = int(input("\033[1;33mBạn muốn xuất phát từ đỉnh số mấy? \033[0m"))  # nhập điểm bắt đầu
            app.duyet_chieu_rong_bfs(diem_bat_dau)  # duyệt bfs
            app.duyet_chieu_sau_dfs(diem_bat_dau)  # duyệt dfs
        elif lua_chon == 4:  
            app.kiem_tra_do_thi_hai_phia()  # kiểm tra hai phía
        elif lua_chon == 5:  
            diem_bat_dau = int(input("\033[1;33mNhập đỉnh xuất phát cần tìm đường: \033[0m"))  # nhập điểm bắt đầu
            app.tim_duong_ngan_nhat_dijkstra(diem_bat_dau)  # tìm đường dijkstra
        elif lua_chon == 6: 
            bd = int(input("\033[1;33mNhập điểm bắt đầu: \033[0m"))  # múc điểm đầu
            kt = int(input("\033[1;33mNhập điểm kết thúc: \033[0m"))  # múc điểm cuối
            app.tim_duong_bellman_ford(bd, kt)  # gọi nó ra chạy
        elif lua_chon == 7:  
            app.tim_cay_khung_nho_nhat_kruskal()  # tìm cây khung kruskal
        elif lua_chon == 8: 
            u = int(input("\033[1;33mNhập đỉnh bắt đầu đoạn tắc đường: \033[0m"))  # nhập điểm đầu
            v = int(input("\033[1;33mNhập đỉnh kết thúc đoạn tắc đường: \033[0m"))  # nhập điểm cuối
            tg = int(input("\033[1;33mNhập số phút bị trễ thêm: \033[0m"))  # nhập độ trễ
            app.cap_nhat_tac_duong(u, v, tg)  # cập nhật tắc đường
        elif lua_chon == 9:  
            don = int(input("\033[1;33mNhập vị trí đón khách (đỉnh): \033[0m"))  # nhập điểm đón
            den = int(input("\033[1;33mNhập vị trí trả khách (đỉnh): \033[0m"))  # nhập điểm trả
            app.ung_dung_dat_xe(don, den)  # tìm đường đặt xe
        elif lua_chon == 10:  #fleury
            bd = int(input("\033[1;33mNhập điểm bắt đầu dò: \033[0m"))  # nhập gốc
            app.fleury(bd)  # sút hàm
        elif lua_chon == 11:  #hierholzer
            bd = int(input("\033[1;33mNhập điểm bắt đầu dò: \033[0m"))  # nhập gốc
            app.hierholzer(bd)  # sút hàm
        elif lua_chon == 12:  # prim
            app.tim_cay_khung_prim()  # xách hàm ra chạy
        elif lua_chon == 13:  #max flow ford fulkerson
            bd = int(input("\033[1;33mNhập điểm phát luồng: \033[0m"))  # hỏi điểm đầu
            kt = int(input("\033[1;33mNhập điểm thu luồng: \033[0m"))  # hỏi điểm đít
            app.luong_cuc_dai_ford_fulkerson(bd, kt)  # bung hàm
        elif lua_chon == 0:  
            print("\033[1;32mCảm ơn bạn đã sử dụng! bai bai.\033[0m") 
            break  # thoát vòng lặp
        else:
            print("\033[1;31mBạn nhập sai phím rồi, thử lại nhé.\033[0m")

if __name__ == "__main__":  # điểm vào chương trình
    os.system('')  #hiển thị màu 
    chay_ung_dung()
