#!/usr/bin/env python
import Tkinter as tk
import numpy as np


class gui_state:
    def __init__(self):
        self.state = None
        self.initialize_gui()

    def initialize_gui(self):
        # initialize gui
        self.master = tk.Tk()
        tk.Label(self.master,
                 text="L:").grid(row=4, column=0)
        tk.Label(self.master,
                 text="U:").grid(row=1, column=4)
        tk.Label(self.master,
                 text="F:").grid(row=4, column=4)
        tk.Label(self.master,
                 text="D:").grid(row=7, column=4)
        tk.Label(self.master,
                 text="R:").grid(row=4, column=8)
        tk.Label(self.master,
                 text="B:").grid(row=4, column=12)
        tk.Label(self.master,
                 text="Input Action Sequence (Separate Each Action by A Space)\n"
                      "Ex: U Di L2 Ri F B2 ...").grid(row=10, column=17)
        self.eU = self.init_entry()
        self.eL = self.init_entry()
        self.eF = self.init_entry()
        self.eD = self.init_entry()
        self.eR = self.init_entry()
        self.eB = self.init_entry()
        self.action_seq = tk.Entry(self.master, width = 20)

        self.eL[0].grid(row=4, column=1)
        self.eL[1].grid(row=4, column=2)
        self.eL[2].grid(row=4, column=3)
        self.eL[3].grid(row=5, column=1)
        self.eL[4].grid(row=5, column=2)
        self.eL[5].grid(row=5, column=3)
        self.eL[6].grid(row=6, column=1)
        self.eL[7].grid(row=6, column=2)
        self.eL[8].grid(row=6, column=3)

        self.eU[0].grid(row=1, column=5)
        self.eU[1].grid(row=1, column=6)
        self.eU[2].grid(row=1, column=7)
        self.eU[3].grid(row=2, column=5)
        self.eU[4].grid(row=2, column=6)
        self.eU[5].grid(row=2, column=7)
        self.eU[6].grid(row=3, column=5)
        self.eU[7].grid(row=3, column=6)
        self.eU[8].grid(row=3, column=7)

        self.eF[0].grid(row=4, column=5)
        self.eF[1].grid(row=4, column=6)
        self.eF[2].grid(row=4, column=7)
        self.eF[3].grid(row=5, column=5)
        self.eF[4].grid(row=5, column=6)
        self.eF[5].grid(row=5, column=7)
        self.eF[6].grid(row=6, column=5)
        self.eF[7].grid(row=6, column=6)
        self.eF[8].grid(row=6, column=7)

        self.eD[0].grid(row=7, column=5)
        self.eD[1].grid(row=7, column=6)
        self.eD[2].grid(row=7, column=7)
        self.eD[3].grid(row=8, column=5)
        self.eD[4].grid(row=8, column=6)
        self.eD[5].grid(row=8, column=7)
        self.eD[6].grid(row=9, column=5)
        self.eD[7].grid(row=9, column=6)
        self.eD[8].grid(row=9, column=7)

        self.eR[0].grid(row=4, column=9)
        self.eR[1].grid(row=4, column=10)
        self.eR[2].grid(row=4, column=11)
        self.eR[3].grid(row=5, column=9)
        self.eR[4].grid(row=5, column=10)
        self.eR[5].grid(row=5, column=11)
        self.eR[6].grid(row=6, column=9)
        self.eR[7].grid(row=6, column=10)
        self.eR[8].grid(row=6, column=11)

        self.eB[0].grid(row=4, column=13)
        self.eB[1].grid(row=4, column=14)
        self.eB[2].grid(row=4, column=15)
        self.eB[3].grid(row=5, column=13)
        self.eB[4].grid(row=5, column=14)
        self.eB[5].grid(row=5, column=15)
        self.eB[6].grid(row=6, column=13)
        self.eB[7].grid(row=6, column=14)
        self.eB[8].grid(row=6, column=15)

        self.action_seq.grid(row=11, column=17)

        tk.Button(self.master,
                  text='Quit',
                  command=self.master.quit).grid(row=11,
                                            column=0,
                                            sticky=tk.W,
                                            pady=4)
        tk.Button(self.master,
                  text='Read', command=self.read_in_cube_state).grid(row=12,
                                                               column=0,
                                                               sticky=tk.W,
                                                               pady=4)
        tk.Button(self.master,
                  text='Reset', command=self.reset_window).grid(row=13,
                                                                     column=0,
                                                                     sticky=tk.W,
                                                                     pady=4)
        #tk.Button(self.master,
        #          text='Solve', command=self.solved_color).grid(row=14,
        #                                                        column=0,
        #                                                        sticky=tk.W,
        #                                                        pady=4)
        tk.Button(self.master,
                  text='Take Actions', command=self.take_actions).grid(row=12,
                                                                column=17,
                                                                sticky=tk.W,
                                                                pady=4)

        tk.mainloop()

    def reset_window(self):
        self.master.destroy()
        self.initialize_gui()

    def init_entry(self):
        face = []
        for i in range(9):
            face.append(tk.Entry(self.master, width=1))
        return face

    def read_in_cube_state(self):
        self.state = []
        # get L face colors
        self.state.append(self.state_to_array(self.eL))
        # get R face colors
        self.state.append(self.state_to_array(self.eR))
        # get U colors
        self.state.append(self.state_to_array(self.eU))
        # get D
        self.state.append(self.state_to_array(self.eD))
        # get F
        self.state.append(self.state_to_array(self.eF))
        # get B
        self.state.append(self.state_to_array(self.eB))
        self.state = np.array(self.state)
        self.vis_cur_state()

    def copy_face_edge(self, face, e1, e2, e3, e4):
        u_e = np.copy(face[0, :])
        r_e = np.copy(face[:, 2])
        d_e = np.copy(face[2, :])
        l_e = np.copy(face[:, 0])
        e1t, e2t, e3t, e4t = np.copy(e1), np.copy(e2), np.copy(e3), np.copy(e4)
        return u_e, r_e, d_e, l_e, e1t, e2t, e3t, e4t

    def change_state(self, addr, input):
        for i in range(3):
            addr[i] = input[i]


    def take_action(self, action, face, e1, e2, e3, e4):
        u_e, r_e, d_e, l_e, e1t, e2t, e3t, e4t = self.copy_face_edge(face, e1, e2, e3, e4)
        if action == 0: # clockwise 90
            # face rotation
            self.change_state(face[0, :], np.flip(l_e))
            self.change_state(face[:, 2], u_e)
            self.change_state(face[2, :], np.flip(r_e))
            self.change_state(face[:, 0], d_e)
            # edges
            self.change_state(e1, np.flip(e4t))
            self.change_state(e2, e1t)
            self.change_state(e3, np.flip(e2t))
            self.change_state(e4, e3t)
        elif action == 1: # counter clockwise 90
            # face rotation
            self.change_state(face[0, :], r_e)
            self.change_state(face[:, 2], np.flip(d_e))
            self.change_state(face[2, :], l_e)
            self.change_state(face[:, 0], np.flip(u_e))
            # edges
            self.change_state(e1, e2t)
            self.change_state(e2, np.flip(e3t))
            self.change_state(e3, e4t)
            self.change_state(e4, np.flip(e1t))
        else: # 180
            self.change_state(face[0, :], np.flip(d_e))
            self.change_state(face[:, 2], np.flip(l_e))
            self.change_state(face[2, :], np.flip(u_e))
            self.change_state(face[:, 0], np.flip(r_e))
            # edges
            self.change_state(e1, np.flip(e3t))
            self.change_state(e2, np.flip(e4t))
            self.change_state(e3, np.flip(e1t))
            self.change_state(e4, np.flip(e2t))

    def validate_colors(self, e):
        all_colors = ['W', 'G', 'R', 'B', 'Y', 'O']
        for te in e:
            if not te.get() in all_colors:
                return False
        return True

    def validate_actions(self, a_list):
        all_actions = ['F', 'Fi', 'F2',
                       'B', 'Bi', 'B2',
                       'U', 'Ui', 'U2',
                       'D', 'Di', 'D2',
                       'L', 'Li', 'L2',
                       'R', 'Ri', 'R2']
        for a in a_list:
            if not a in all_actions:
                return False

        return True

    def state_to_array(self, e):
        if not self.validate_colors(e):
            print('Incorrect Input Color')
        return np.array([[e[0].get(), e[1].get(), e[2].get()],
                         [e[3].get(), e[4].get(), e[5].get()],
                         [e[6].get(), e[7].get(), e[8].get()]])

    def set_full_color(self, c):
        return np.array([[c, c, c],
                         [c, c, c],
                         [c, c, c]])

    def solved_color(self):
        self.state = []
        self.state.append(self.set_full_color('O'))
        # get R face colors
        self.state.append(self.set_full_color('R'))
        # get U colors
        self.state.append(self.set_full_color('W'))
        # get D
        self.state.append(self.set_full_color('Y'))
        # get F
        self.state.append(self.set_full_color('G'))
        # get B
        self.state.append(self.set_full_color('B'))
        self.state = np.array(self.state)
        self.vis_cur_state()

    def get_cur_faces(self):
        U = self.state[2]
        L = self.state[0]
        F = self.state[4]
        R = self.state[1]
        B = self.state[5]
        D = self.state[3]
        return L, R, U, D, F, B

    def vis_cur_state(self):
        L, R, U, D, F, B = self.get_cur_faces()
        print('')
        print('                 U: ' + str(U[0]))
        print('                    ' + str(U[1]))
        print('                    ' + str(U[2]))
        print('')
        print('L: ' + str(L[0]) + ' F: ' + str(F[0]) + ' R: ' + str(R[0]) + ' B: ' + str(B[0]))
        print('   ' + str(L[1]) + '    ' + str(F[1]) + '    ' + str(R[1]) + '    ' + str(B[1]))
        print('   ' + str(L[2]) + '    ' + str(F[2]) + '    ' + str(R[2]) + '    ' + str(B[2]))
        print('')
        print('                 D: ' + str(D[0]))
        print('                    ' + str(D[1]))
        print('                    ' + str(D[2]))

    def take_actions(self):
        sequence = self.action_seq.get().split()
        # check actions
        if not self.validate_actions(sequence):
            print('Invalide action sequence')
            return
        # execute actions
        L, R, U, D, F, B = self.get_cur_faces()
        for a in sequence:
            print a
            if 'F' in a:
                face = F
                e1, e2, e3, e4 = U[2], R[:, 0], D[0], L[:, 2]
            elif 'L' in a:
                face = L
                e1, e2, e3, e4 = U[:, 0], F[:, 0], np.flip(D[:, 0]), B[:, 2]
            elif 'R' in a:
                face = R
                e1, e2, e3, e4 = np.flip(U[:, 2]), B[:, 0], D[:, 2], F[:, 2]
            elif 'U' in a:
                face = U
                e1, e2, e3, e4 = np.flip(B[0]), np.flip(R[0]), F[0], L[0]
            elif 'D' in a:
                face = D
                e1, e2, e3, e4 = F[2], R[2], np.flip(B[2]), np.flip(L[2])
            else:
                face = B
                e1, e2, e3, e4 = np.flip(U[0]), L[:, 0], np.flip(D[2]), R[:, 2]

            action = 0
            if 'i' in a:
                action = 1
            elif '2' in a:
                action = 2

            self.take_action(action, face, e1, e2, e3, e4)
            self.vis_cur_state()


if __name__ == '__main__':
    gui = gui_state()