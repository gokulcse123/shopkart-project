/* ========================================================
   SHOPKART ADMIN — CUSTOM ACTION TOOLBAR & POPUP CONFIRMATION
   ======================================================== */
document.addEventListener('DOMContentLoaded', function () {
    const actionContainer = document.querySelector('.actions');
    const actionSelect = document.querySelector('select[name="action"]');
    const goButton = document.querySelector('button[name="index"]');
    const changelistForm = document.getElementById('changelist-form');

    if (actionContainer && actionSelect && changelistForm) {
        // Hide standard ugly dropdown and go button
        actionSelect.style.display = 'none';
        if (goButton) goButton.style.display = 'none';

        // Check if select2 container was attached and hide it
        const hideSelect2 = function () {
            const s2List = actionContainer.querySelectorAll('.select2, .select2-container');
            s2List.forEach(s2 => s2.style.setProperty('display', 'none', 'important'));
        };
        hideSelect2();
        setTimeout(hideSelect2, 200);
        setTimeout(hideSelect2, 600);

        // Create our sleek Top Action Toolbar
        const customBar = document.createElement('div');
        customBar.className = 'custom-action-toolbar';
        customBar.innerHTML = `
            <div class="d-flex align-items-center justify-content-between flex-wrap gap-2 w-100 py-1">
                <div class="d-flex align-items-center gap-2">
                    <span class="custom-selection-pill">
                        <i class="fas fa-check-double text-primary me-1"></i>
                        <span id="customSelectedCount">0</span> selected
                    </span>
                    <span class="text-muted small d-none d-sm-inline">Select items with checkbox to manage</span>
                </div>
                <div>
                    <button type="button" id="customDeleteBtn" class="btn btn-danger btn-sm shadow-sm px-3 py-1 disabled" style="border-radius: 8px; font-weight: 600; opacity: 0.55; cursor: not-allowed;">
                        <i class="fas fa-trash-alt me-1"></i> Delete Selected
                    </button>
                </div>
            </div>
        `;
        actionContainer.appendChild(customBar);

        const deleteBtn = document.getElementById('customDeleteBtn');
        const countSpan = document.getElementById('customSelectedCount');

        function updateSelectedState() {
            const checkedBoxes = changelistForm.querySelectorAll('input.action-select:checked');
            const count = checkedBoxes.length;
            if (countSpan) countSpan.textContent = count;

            if (deleteBtn) {
                if (count > 0) {
                    deleteBtn.classList.remove('disabled');
                    deleteBtn.style.opacity = '1';
                    deleteBtn.style.cursor = 'pointer';
                    deleteBtn.innerHTML = `<i class="fas fa-trash-alt me-1"></i> Delete (${count}) Selected`;
                } else {
                    deleteBtn.classList.add('disabled');
                    deleteBtn.style.opacity = '0.55';
                    deleteBtn.style.cursor = 'not-allowed';
                    deleteBtn.innerHTML = `<i class="fas fa-trash-alt me-1"></i> Delete Selected`;
                }
            }
        }

        // Listen for checkbox changes (including 'select all')
        changelistForm.addEventListener('change', function (e) {
            if (e.target.classList.contains('action-select') || e.target.id === 'action-toggle') {
                setTimeout(updateSelectedState, 50);
            }
        });

        // Click on modern Delete Selected button
        if (deleteBtn) {
            deleteBtn.addEventListener('click', function () {
                const checkedBoxes = changelistForm.querySelectorAll('input.action-select:checked');
                if (checkedBoxes.length === 0) return;

                const confirmMsg = `Do you want to delete the ${checkedBoxes.length} selected item(s)?\n\nClick OK to confirm permanent deletion.`;
                if (window.confirm(confirmMsg)) {
                    actionSelect.value = 'delete_selected';
                    changelistForm.submit();
                }
            });
        }

        updateSelectedState();
    }
});
