def solution(id_list, report, k):
    answer = []
    report_dict = dict()
    mail_dict = dict()
    
    for id in id_list:
        report_dict[id] = set()
        mail_dict[id] = 0
    
    for r in report:
        # u1: 신고한 사람
        # u2: 신고당한 사람
        u1, u2 = r.split(" ")
        
        report_dict[u2].add(u1)
    
    for id in id_list:
        if len(report_dict[id]) >= k:
            for m_id in report_dict[id]:
                mail_dict[m_id] += 1
    
    for id in id_list:
        answer.append(mail_dict[id])
    
    return answer