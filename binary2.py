def binary(l,target,l_ind,h_ind):
    if l_ind>h_ind:
        return -1
    m_ind=(l_ind+h_ind)//2
    if l[m_ind]==target:
        return m_ind
    elif l[m_ind]<target:
        l_ind=m_ind+1
        return binary(l,target,l_ind,h_ind)
    h_ind=m_ind-1
    return binary(l,target,l_ind,h_ind)    
l=[5,7,10,12,19,24,29,50]
target=29
l_ind=0
h_ind=len(l)-1
print(binary(l,target,l_ind,h_ind))

    
