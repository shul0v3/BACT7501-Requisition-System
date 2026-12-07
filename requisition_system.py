class RequisitionSystem:
    # Shared counter and stats across all requisitions
    _id_counter = 10000
    total_submitted = 0
    total_approved = 0
    total_pending = 0
    total_not_approved = 0
    all_requisitions = []

    def __init__(self, date="", staff_id="", staff_name=""):
        # Give each new requisition a unique ID starting from 10001
        RequisitionSystem._id_counter += 1
        self.requisition_id = RequisitionSystem._id_counter

        self.date = date
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.items = []
        self.total = 0.0
        self.status = "Pending"
        self.approval_ref = "Not available"